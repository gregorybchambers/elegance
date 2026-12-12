# Fabric notebook source

# CELL ********************

%pip install pandas==2.2.2 python-dateutil

# CELL ********************

%run ./shared_config

# CELL ********************

def standardize_region(code):
    # map region codes to names
    mapping = {"N": "North", "S": "South", "E": "East", "W": "West"}
    return mapping.get(code, "Unknown")

standardize_region_udf = udf(standardize_region)

# CELL ********************

lines = spark.table("Sales_Silver_Prod.order_lines")
customers = spark.table("Sales_Silver_Prod.customers")

fact = (lines.join(customers, "customer_id")
             .withColumn("region_name", standardize_region_udf("region_code"))
             .select("order_id", "line_number", "order_date", "customer_id",
                     "region_name", "amount_usd", "cost_usd"))

# CELL ********************

fact.write.mode("overwrite").saveAsTable("Sales_Gold_Prod.fact_sales")
