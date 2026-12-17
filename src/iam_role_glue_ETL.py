import boto3
import json
from botocore.exceptions import ClientError

# AWS Configuration
PROFILE_NAME = "olist-project"
REGION = "ap-south-1"

ROLE_NAME = "OlistGlueETLRole"

BRONZE_BUCKET = "olist-etl-jusku-bronze"
SILVER_BUCKET = "olist-etl-jusku-silver"

session = boto3.Session(
    profile_name=PROFILE_NAME,
    region_name=REGION
)

iam = session.client("iam")

def create_glue_etl_role():

    # 1. Glue service trust policy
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

    try:

        # Create IAM Role
        try:
            response = iam.create_role(
                RoleName=ROLE_NAME,
                AssumeRolePolicyDocument=json.dumps(trust_policy),
                Description= "IAM role for Olist Bronze to Silver Glue ETL jobs"
            )
            
            role_arn=response["Role"]["Arn"]
            print(f"IAM role created : {role_arn}")

        except iam.exceptions.EntityAlreadyExistsException:
            response = iam.get_role(RoleName=ROLE_NAME)
            role_arn = response["Role"]["Arn"]
            print(f"IAM role already Exists: {role_arn}")

        # Attach AWS managed Glue Ploicy
        iam.attach_role_policy(
            RoleName=ROLE_NAME,
            PolicyArn="arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
        )

        print("AWSGlueServiceRolePolicy attached Successfully")

        # Custom S3 permissions
        s3_policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Effect": "Allow",
                    "Action": [
                        "s3:ListBucket"
                    ],
                    "Resource": [
                        f"arn:aws:s3:::{BRONZE_BUCKET}",
                        f"arn:aws:s3:::{SILVER_BUCKET}"
                    ]
                },
                {
                    "Effect": "Allow",
                    "Action": [
                        "s3:GetObject"
                    ],
                    "Resource": [
                        f"arn:aws:s3:::{BRONZE_BUCKET}/*"
                    ]
                },
                {
                    "Effect": "Allow",
                    "Action": [
                        "s3:PutObject",
                        "s3:AbortMultipartUpload"
                    ],
                    "Resource": [
                        f"arn:aws:s3:::{SILVER_BUCKET}/*"
                    ]
                }
            ]
        }

        iam.put_role_policy(
            RoleName=ROLE_NAME,
            PolicyName="OlistETLS3Access",
            PolicyDocument=json.dumps(s3_policy)
        )

        print("Custom S3 policy attached successfully")
        print("Glue ETL IAM role setup completed!")

    except ClientError as error:
        print(f"AWS IAM Error: {error}")
        raise

if __name__=="__main__":
    create_glue_etl_role()