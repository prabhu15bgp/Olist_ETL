import boto3
import json
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"

ROLE_NAME = "OlistGlueCrawlerRole"

BRONZE_BUCKET = "olist-etl-jusku-bronze"

def create_glue_role():
    
    try:
        session = boto3.Session(
            profile_name = PROFILE_NAME,
            region_name = REGION
        )

        iam = session.client("iam")

        # Trust policy
        trust_policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Principal": {
                        "Service": "glue.amazonaws.com"
                    },
                    "Action": "sts:AssumeRole"
                }
            ]
        }

        # Create IAM Role
        response = iam.create_role(
            RoleName=ROLE_NAME,
            AssumeRolePolicyDocument=json.dumps(trust_policy),
            Description="IAM Role for Olist Glue Crawler"
        )

        print("IAM Role created successfully!")

        role_arn=response["Role"]["Arn"]

        # Attach AWS managed policy
        iam.attach_role_policy(
            RoleName=ROLE_NAME,
            PolicyArn="arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
        )

        # S3 Read Permission
        s3_policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Action": [
                        "s3:ListBucket"
                    ],
                    "Resource": f"arn:aws:s3:::{BRONZE_BUCKET}"
                },
                {
                    "Effect": "Allow",
                    "Action": [
                        "s3:GetObject"
                    ],
                    "Resource": f"arn:aws:s3:::{BRONZE_BUCKET}/*"
                }
            ]
        }

        iam.put_role_policy(
            RoleName=ROLE_NAME,
            PolicyName="OlistBronzeReadAccess",
            PolicyDocument=json.dumps(s3_policy)
        )

        print("S3 read permission attached!")
        print("Role ARN:", role_arn)

    except ClientError as error:

        error_code = error.response["Error"]["Code"]

        if error_code == "EntityAlreadyExists":
            print("IAM role already exists!")

        else:
            print("AWS Error: ",error)

    except Exception as error:
        print("Unexpected Error: ",error)


if __name__ == "__main__":
    create_glue_role()