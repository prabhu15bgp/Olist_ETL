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

    # Update existing Glue Job
    response=glue.update_job(
        JobName="olist-bronze-to-silver",
        JobUpdate={
            "Role":"arn:aws:iam::922685583478:role/OlistGlueETLRole",
            "Command":{
                "Name":"glueetl",
                "ScriptLocation":f"s3://{script_bucket}/{script_key}",
                "PythonVersion":"3"
            },

            "DefaultArguments" : {
                "--DATABASE_NAME": "olist-etl-db",
                "--SILVER_BUCKET": "olist-etl-jusku-silver",
                "--job-language": "python"
            },

            "GlueVersion": "5.0",
            "WorkerType": "G.1X",
            "NumberOfWorkers": 2

        }
        
    )

    print("Glue Job Configuration updated Successfully!")

    # Start Glue Job
    run_response = glue.start_job_run(
        JobName="olist-bronze-to-silver"
    )

    print("Glue Job Started Successfully")
    print("Job Run ID:",run_response["JobRunId"])

if __name__ == "__main__":
    main()