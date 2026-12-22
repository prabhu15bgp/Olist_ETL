import boto3
from pathlib import Path

def main():
    # AWS Configuration
    session =boto3.Session(
        profile_name="olist-project",
        region_name="ap-south-1"
    )

    # Create S3 client
    s3=session.client("s3")

    # Create Glue client
    glue = session.client("glue")

    # Local ETL Script location
    script_path =(
        Path(__file__).resolve().parents[1]
        /"bronze_to_silver"
        /"glue_bronze_to_silver.py"
    )

    # S3 Script Location
    script_bucket="olist-etl-jusku-bronze"
    script_key="glue-scripts/glue_bronze_to_silver.py"

    # Upload ETL script to S3
    s3.upload_file(
        str(script_path),
        script_bucket,
        script_key
    )

    print("ETL Script Uploaded Successfully")

    response=glue.create_job(
        Name="olist-bronze-to-silver",
        Role="arn:aws:iam::922685583478:role/OlistGlueETLRole",
        Command={
            "Name":"glueetl",
            "ScriptLocation":f"s3://{script_bucket}/{script_key}",
            "PythonVersion":"3"
        },
        GlueVersion="5.0",
        WorkerType="G.1X",
        NumberOfWorkers=2
    )

    print("Glue job created Successfully!")
    print("Job Name:",response["Name"])

if __name__ == "__main__":
    main()