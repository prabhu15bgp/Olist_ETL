import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions

from pyspark.context import SparkContext
from pyspark.sql import functions as F

# Get Job parameters
args = getResolvedOptions(
    sys.argv,
    ["JOB_NAME","DATABASE_NAME","SILVER_BUCKET"]
)

# Initialize Glue and Spark
sc = SparkContext.getOrCreate()
glue_context = GlueContext(sc)
spark=glue_context.spark_session

# Initialize Glue Job
job = Job(glue_context)
job.init(args["JOB_NAME"],args)

# Store Parameters
database = args["DATABASE_NAME"]
silver_bucket = args["SILVER_BUCKET"]

# Read Orders table from  Glue Data Catalog
source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_orders_dataset"
)

# Convert DynamicFrame to Spark DataFrame
orders_df =source.toDF()

print("Orders Schema : ")
orders_df.printSchema()

print("Total Records: ",orders_df.count())

orders_df.show(5,truncate=False)

# Commit Glue Job
job.commit()