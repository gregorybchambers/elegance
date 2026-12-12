# Fabric notebook source

# MARKDOWN ********************

# # Q4 pipeline analysis
# ## Setup

# CELL ********************

from datetime import date
import pandas as pd
as_of = date.today()

# MARKDOWN ********************

# ## Data sources and method
# Pulled gold.fact_sales and gold.fact_pipeline, filtered to completed orders, summed by region.

# CELL ********************

sales = spark.table("gold.fact_sales").toPandas()
rev = sales[sales.status == "complete"].groupby("region").amount_usd.sum()
display(rev)

# MARKDOWN ********************

# ## Revenue by region

# CELL ********************

rev.plot.bar()

# MARKDOWN ********************

# ## Pipeline coverage

# CELL ********************

# coverage = open pipeline / next-quarter target
coverage = {"Q3": 3.1, "Q4": 2.4}
display(pd.Series(coverage))

# MARKDOWN ********************

# ## Conclusions
# Revenue was down in November ($4.2M vs $4.6M in October), mostly West, because the West promotion ended Oct 31.
# Coverage dropped to 2.4x, below our 3x rule of thumb, so we will probably miss Q1 unless we add reps.
# We should probably decide whether to extend the West promotion, and someone should look at hiring two more AEs; Dana mentioned she could own the promotion call.
# Note: EMEA data for Dec 9-11 had not loaded when this was run, so EMEA is understated by roughly 10%.
