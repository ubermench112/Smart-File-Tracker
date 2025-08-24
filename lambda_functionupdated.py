import boto3
import json
from datetime import datetime
import hashlib

# Initialize AWS clients outside the handler for performance
s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

# Reference your DynamoDB table (replace with your actual table name)
table = dynamodb.Table('smart-file-tracker')

def lambda_handler(event, context):
    # Extract source bucket name and object key from the S3 event trigger
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    # Define your destination bucket name (where files will be copied)
    dest_bucket = 'smart-destination-bucket'
    
    try:
        # Retrieve the uploaded file object from the source S3 bucket
        obj = s3.get_object(Bucket=source_bucket, Key=key)
        
        # Read the entire file content into memory to compute the hash
        file_content = obj['Body'].read()
        
        # Calculate SHA-256 hash of the file content — this acts as a unique fingerprint
        file_hash = hashlib.sha256(file_content).hexdigest()
        
        # Query DynamoDB table to check if this file hash already exists (deduplication check)
        response = table.get_item(Key={'file_hash': file_hash})
        
        if 'Item' in response:
            # If the file hash is found, it means this file has already been processed before
            # Skip copying and return a success message indicating duplicate detection
            return {
                'statusCode': 200,
                'body': json.dumps('Duplicate file detected. Skipping copy.')
            }
        
        # If the file is new (hash not found), proceed to copy the file to the destination bucket
        copy_source = {'Bucket': source_bucket, 'Key': key}
        s3.copy_object(CopySource=copy_source, Bucket=dest_bucket, Key=key)
        
        # Extract metadata like file size from the source object metadata
        file_size = obj['ContentLength']
        
        # Record the current UTC time as the upload/copy timestamp
        upload_time = datetime.utcnow().isoformat()
        
        # Store the file metadata along with the hash in DynamoDB to track processed files
        table.put_item(
            Item={
                'file_hash': file_hash,   # Primary key in DynamoDB, used for deduplication
                'file_name': key,
                'file_size': file_size,
                'upload_time': upload_time,
                'source_bucket': source_bucket,
                'dest_bucket': dest_bucket
            }
        )
        
        # Return a success response indicating the file was copied and metadata saved
        return {
            'statusCode': 200,
            'body': json.dumps('File copied and metadata saved!')
        }
        
    except Exception as e:
        # Catch any error during the process and print it for debugging
        print(f"Error: {str(e)}")
        
        # Return a generic error response
        return {
            'statusCode': 500,
            'body': json.dumps('Error occurred during processing.')
        }

