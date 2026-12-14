import boto3
from botocore.exceptions import ClientError, BotoCoreError

try:
    # Create AWS session using existing CLI profile
    session = boto3.Session(
        profile_name="olist-project",
        region_name="ap-south-1"
    )

    # Connect to AWS STS
    sts = session.client("sts")

    # Verify AWS identity
    response = sts.get_caller_identity()

    print("AWS Connection Successfull")
    print("--------------------------")
    print("Account ID: ",response["Account"])
    print("IAM User: ",response["Arn"])
    print("User ID: ",response["UserId"])

except (ClientError,BotoCoreError) as error:
    print("AWS Connection Failed!")
    print("Error: ",error)

except Exception as error:
    print("Unexpected Error: ",error)