import boto3
from pathlib import Path
from botocore.exceptions import ClientError

# AWS configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"

# S3 buckets
BRONZE_BUCKET = "olist-etl-jusku-bronze"
SILVER_BUCKET = "olist-etl-jusku-silver"
GOLD_BUCKET = "olist-etl-jusku-gold"

# Local project directory and CSV Location
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH =PROJECT_ROOT / "data" / "raw"

DATASETS = [
    "customers",
    "geolocation",
    "order_items",
    "order_payments",
    "order_reviews",
    "orders",
    "products",
    "sellers",
    "category_translation"
]

# Gold analytical folders
GOLD_DATASETS = [
    "sales_summary",
    "customer_analytics",
    "product_performance",
    "seller_performance",
    "delivery_performance",
    "payment_analysis"
]

def create_folders():

    session = boto3.Session(
        profile_name=PROFILE_NAME,
        region_name=REGION
    )

    s3=session.client("s3")

    bucket_structure = {
        BRONZE_BUCKET : DATASETS,
        SILVER_BUCKET : DATASETS,
        GOLD_BUCKET :GOLD_DATASETS
    }

    for bucket, folders in bucket_structure.items():

        print(f"\n Processing bucket: {bucket}")

        for folder in folders:

            try:
                s3.put_object(
                    Bucket=bucket,
                    Key=f"{folder}/",
                    Body=b""
                )

                print(f"Created: {folder}/")

            except ClientError as error:
                print(f"Failed to create {folder}:{error}")

    print("\n folder creation completed!")

if __name__ == "__main__":
    create_folders()