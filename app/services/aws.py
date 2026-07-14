import boto3
import os

def upload_to_s3(file_path: str, object_name: str = None) -> bool:
    """
    Upload a file to an S3 bucket.
    """
    bucket_name = os.getenv("S3_BUCKET_NAME")
    if not bucket_name or bucket_name == "urban-monitor-bucket":
         print("S3 bucket not properly configured. Skipping upload.")
         return False

    s3_client = boto3.client(
        's3',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_REGION')
    )

    if object_name is None:
        object_name = os.path.basename(file_path)

    try:
        s3_client.upload_file(file_path, bucket_name, object_name)
        return True
    except Exception as e:
        print(f"Error uploading to S3: {e}")
        return False
