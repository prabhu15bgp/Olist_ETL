import boto3
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME="olist-project"
REGION="ap-south-1"

# Glue Configuration
CRAWLER_NAME="olist_bronze_crawler"
DATABASE_NAME="olist-etl-db"
ROLE_NAME="OlistGlueCrawlerRole"

# S3 Configuration
BRONZE_BUCKET = "olist-etl-jusku-bronze"
S3_PATH = f"s3://{BRONZE_BUCKET}/"

def create_glue_crawler():

    try:
        # Create AWS Session
        session = boto3.Session(
            profile_name=PROFILE_NAME,
            region_name=REGION
        )

        glue=session.client("glue")
        iam=session.client("iam")

        # RFetrive Iam role

        role_response=iam.get_role(
            RoleName=ROLE_NAME
        )
        
        # print("IAM Role Response:", role_response)

        role_arn = role_response["Role"]["Arn"]

        print("IAM Role ARN: ",role_arn)

        # Check whether the crawler already exists
        try:

            glue.get_crawler(
                Name=CRAWLER_NAME
            )

            print("Crawler already exists: ", CRAWLER_NAME)
            return
        
        except glue.exceptions.EntityNotFoundException:
            pass

        # Create Glue Crawler
        response =glue.create_crawler(

            Name = CRAWLER_NAME,

            Role = role_arn,

            DatabaseName=DATABASE_NAME,

            Targets={
                "S3Targets":[
                    {
                        "Path" : S3_PATH
                    }
                ]
            },

            TablePrefix="olist_",

            Description ="Crawler for Olist Bronze layer CSV Files",

            SchemaChangePolicy ={
                "UpdateBehavior":"UPDATE_IN_DATABASE",
                "DeleteBehavior":"DEPRECATE_IN_DATABASE"
            },

            RecrawlPolicy={
                "RecrawlBehavior":"CRAWL_EVERYTHING"
            },

            Tags={
                "Project" : "Olist-ETL",
                "Layer" : "Bronze",
                "Environment" :"Development"
            }

        )

        print("Glue Crawler created Successfully!")
        print("Crawler name : ", CRAWLER_NAME)
        print("S3 Source : ", S3_PATH)
        print("Glue Database : ",DATABASE_NAME)

    except ClientError as error:
        print("AWS Error: ", error.response["Error"]["Code"])
        print("Message: ",error.response["Error"]["Message"])

    except Exception as error:
        print("Unexpected Error: ", error)


if __name__=="__main__":
    create_glue_crawler()
