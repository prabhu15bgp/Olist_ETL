import boto3
from pathlib import Path
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME= "olist-project"
REGION = "ap-south-1"

# S3 Bucket
BRONZE_BUCKET = "olist-etl-jusku-bronze"

# Local project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw"

def upload_files():

    session = boto3.Session(
        profile_name=PROFILE_NAME,
        region_name=REGION
    )

    s3 = session.client("s3")

    for file_path in RAW_DATA_PATH.glob("*.csv"):

        try:
            s3.upload_file(
                str(file_path),
                BRONZE_BUCKET,
                f"{file_path.stem}/{file_path.name}"
            )

            print(f" Uploaded : {file_path.name}")

        except ClientError as error:
            print(f" Failed : {file_path.name} - {error}")

    print("\n File upload Completed")

if __name__ == "__main__":
    upload_files()