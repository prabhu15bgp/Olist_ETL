import boto3
from pathlib import Path
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"

# S3 Bucket name should be globally Unique
BUCKETS = [
    "olist-etl-jusku-bronze",
    "olist-etl-jusku-silver",
    "olist-etl-jusku-gold"
]

def create_buckets():
    session=boto3.Session(
        profile_name=PROFILE_NAME,
        region_name=REGION
    )

    s3=session.client("s3")

    for bucket_name in BUCKETS:

        try:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={
                    "LocationConstraint": REGION
                }
            )

            print(f"Successfully created: {bucket_name}")

        except ClientError as error:

            error_code = error.response["Error"]["Code"]

            if error_code == "BucketAlreadyOwnedByYou":
                print(f"Bucket already exists: {bucket_name}")

            elif error_code == "BucketAlreadyExists":
                print(f"Bucket name Unavilable: {bucket_name}")

            else:
                print(f" Error creating {bucket_name} : {error}")


if __name__ == "__main__":
    create_buckets()