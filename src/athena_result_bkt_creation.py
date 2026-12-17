
import boto3
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"
BUCKET_NAME = "olist-etl-athena-results"


def create_athena_results_bucket():

    session = boto3.Session(
        profile_name=PROFILE_NAME,
        region_name=REGION
    )

    s3 = session.client("s3")

    try:
        # Check whether bucket already exists and is accessible
        s3.head_bucket(Bucket=BUCKET_NAME)
        print(f"Bucket already exists: {BUCKET_NAME}")

    except ClientError as error:
        error_code = error.response["Error"]["Code"]

        if error_code in ["404", "NoSuchBucket", "NotFound"]:
            try:
                # Create bucket in Mumbai
                s3.create_bucket(
                    Bucket=BUCKET_NAME,
                    CreateBucketConfiguration={
                        "LocationConstraint": REGION
                    }
                )

                print(f"Bucket created successfully: {BUCKET_NAME}")

            except ClientError as create_error:
                print("Bucket creation failed:", create_error)
                raise

        elif error_code in ["403", "AccessDenied"]:
            print("Access denied. Check your S3 permissions.")
            raise

        else:
            print("Unexpected error:", error)
            raise


if __name__ == "__main__":
    create_athena_results_bucket()
