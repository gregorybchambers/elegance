# Databricks notebook source
# MAGIC %md
# MAGIC # Daily revenue load
# MAGIC This notebook loads daily revenue into the gold table.

# COMMAND ----------

# MAGIC %run ./config

# COMMAND ----------

from datetime import datetime, timedelta
from pyspark.sql import functions as F

# get yesterday's date
run_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

# COMMAND ----------

# read the orders table
orders = spark.sql(f"SELECT * FROM {CATALOG}.silver.orders WHERE order_date = '{run_date}'")
lines = spark.sql("SELECT * FROM prod.silver.order_lines")

# COMMAND ----------

# join orders to lines
df = orders.join(lines, "order_id", "left")
df = df.dropDuplicates()

# COMMAND ----------

# filter out bad rows just in case
df = df.filter(F.col("order_id").isNotNull())
df = df.filter(F.col("amount_usd").isNotNull())

# COMMAND ----------

# calculate revenue
revenue = df.filter(F.col("status") == "complete").groupBy("order_date").agg(F.sum("amount_usd").alias("revenue_usd"))

# COMMAND ----------

# write to gold
revenue.write.mode("append").saveAsTable("prod.gold.daily_revenue")

# COMMAND ----------

# check the result
display(spark.sql("SELECT order_date, SUM(amount_usd) FROM prod.silver.orders WHERE status = 'complete' GROUP BY order_date ORDER BY order_date DESC LIMIT 7"))
