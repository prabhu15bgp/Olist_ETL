import boto3
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"

DATABASE_NAME = "olist-etl-db"

def create_database():

    try:
        session = boto3.Session(
            profile_name=PROFILE_NAME,
            region_name=REGION
        )

        glue = session.client("glue")

        glue.create_database(
            DatabaseInput={
                "Name" : DATABASE_NAME,
                "Description" : "Olist ETL Data Catalog database"
            }
        )

        print(f"Database Created Successfully : {DATABASE_NAME}")

    except ClientError as error:

        error_code = error.response["Error"]["Code"]

        if error_code == "AlreadyExistException":
            print(f"Database already Exists: {DATABASE_NAME}")

        else:
            print(f"Failed to create Database: {error}")

    except Exception as error:

        print(f"Unexpected Error : {error}")


if __name__ == "__main__":
    create_database()