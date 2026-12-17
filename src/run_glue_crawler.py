import boto3
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME="olist-project"
REGION="ap-south-1"

# Glue Configuration
CRAWLER_NAME="olist_bronze_crawler"

def run_glue_crawler():

    try:
        
        session=boto3.Session(
            profile_name=PROFILE_NAME,
            region_name=REGION
        )

        glue=session.client("glue")

        #Check Crawler Status
        response = glue.get_crawler(
            Name=CRAWLER_NAME
        )

        state=response["Crawler"]["State"]

        print("Curret Crawler Status: ",state)

        # Start Crawler only if READY
        if state == "READY":

            glue.start_crawler(
                Name=CRAWLER_NAME
            )

            print("Glue Crawler started Successfully")

        elif state == "RUNNING" :

            print("Crawler is already Running.")

        else:

            print("Crawler is currently Stopping. Try agai later")

    except ClientError as error:

        print("AWS Error: ", error.response["Error"]["Code"])
        print("Message: ",error.response["Error"]["Message"])

    except Exception as error:

        print("Unexpected Error: ", error)

if __name__ == "__main__":
    run_glue_crawler()