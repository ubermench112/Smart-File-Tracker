import boto3
import json
from datetime import datetime

s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('smart-file-tracker')

def lambda_handler(event, context):
    # Extract bucket and object key from the event
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    dest_bucket = 'smart-destination-bucket'
    
    try:
        # Copy file from source to destination bucket
        copy_source = {'Bucket': source_bucket, 'Key': key}
        s3.copy_object(CopySource=copy_source, Bucket=dest_bucket, Key=key)
        
        # Get file metadata
        response = s3.head_object(Bucket=source_bucket, Key=key)
        file_size = response['ContentLength']
        upload_time = datetime.utcnow().isoformat()
        
        # Store metadata in DynamoDB
        table.put_item(
            Item={
                'file_name': key,
                'file_size': file_size,
                'upload_time': upload_time,
                'source_bucket': source_bucket,
                'dest_bucket': dest_bucket
            }
        )
        
        return {
            'statusCode': 200,
            'body': json.dumps('File copied and metadata saved!')
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps('Error occurred during processing.')
        }
