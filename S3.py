import boto3
import os
from dotenv import load_dotenv;
from botocore.exceptions import NoCredentialsError

load_dotenv()

s3 = boto3.client(
    's3',
    region_name=os.getenv('AWS_REGION'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY')
)

try:
    buckets = s3.list_buckets()
    for bucket in buckets['Buckets']:
        print(bucket['Name'])
except NoCredentialsError:
    print("Credentials not available")



response = s3.list_objects_v2(Bucket='javedbucket-mj')

for obj in response.get('Contents', []):
    print(obj['Key'])


s3.download_file(
    'javedbucket-mj',
    'rawdata/TSLA.csv',
    'TSLA.csv'
)

print("File downloaded successfully")