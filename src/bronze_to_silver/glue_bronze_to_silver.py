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

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_customers_dataset"
)

customers_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_geolocation_dataset"
)

geolocation_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_order_items_dataset"
)

items_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_order_payments_dataset"
)

payments_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_order_reviews_dataset"
)

reviews_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_products_dataset"
)

products_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_olist_sellers_dataset"
)

sellers_df=source.toDF()

source = glue_context.create_dynamic_frame.from_catalog(
    database=database,
    table_name="olist_product_category_name_translation"
)

translation_df=source.toDF()

# Store all Data Frames

dataframes={
    "Orders":orders_df,
    "Customers":customers_df,
    "Geolocation":geolocation_df,
    "Items":items_df,
    "Payments":payments_df,
    "Reviews":reviews_df,
    "Products":products_df,
    "Sellers":sellers_df,
    "CategoryTranslation":translation_df
}

# Display DataFrame Information
for name,df in dataframes.items():
    print(f"\n=============={name}===============")

    print("Schema :")
    df.printSchema()

    print("Total Records: ",df.count())

    print("Sample Record: ")
    df.show(5,truncate=False)

    # Check the NULL Values in each Coloumn
    print("\n Null values in each column: ")

    null_counts = df.select([
        F.count(
            F.when(F.col(c).isNull(), 1)
        ).alias(c)
        for c in df.columns
    ])

    null_counts.show(truncate=False)


# Identify String Columns
string_columns = [
    field.name
    for field in reviews_df.schema.fields
    if field.dataType == F.StringType()
]

# Check Empty Strings in Reviews DataFrame
print("\nEmpty String Counts in Reviews:")

for c in string_columns:
    count = reviews_df.filter(
        F.trim(F.col(c)) == ""
    ).count()

    print(f"{c}: {count}")


reviews_df.groupBy("review_score") \
    .count() \
    .orderBy("review_score") \
    .show(20, truncate=False)

reviews_df.filter(
    ~F.col("review_score").between(1, 5)
).groupBy("review_score") \
 .count() \
 .show(truncate=False)

print("NULL review scores:")

null_score_count=reviews_df.filter(
    F.col("review_score").isNull()
).count()

print(f"NULL review scores: {null_score_count}")

reviews_df.select("review_score") \
    .distinct() \
    .orderBy("review_score") \
    .show(100, truncate=False)

# Commit Glue Job
job.commit()