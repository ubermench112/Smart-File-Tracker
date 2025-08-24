Smart File Tracker

This is my small AWS project which I called Smart File Tracker.
The project is about using AWS Lambda, S3, and DynamoDB together to handle files in real time.

Project Idea

Whenever a file is uploaded in a source S3 bucket, a Lambda function will trigger.
The Lambda will copy the file into a destination bucket and also log details in DynamoDB.
This way, every file is tracked and duplication is avoided.

Architecture

S3 (Source Bucket): Upload any file here.

Lambda Function: Gets triggered automatically when a file comes.

S3 (Destination Bucket): Stores the processed or final version of the file.

DynamoDB Table: Keeps record of all file activities (file name, timestamp, status).

Challenges I Faced

At first, the Lambda trigger was not working. I missed setting correct permissions.

DynamoDB table design was a little confusing in the beginning.

IAM roles gave me errors due to missing S3 and DynamoDB access.

Testing the flow end-to-end took time because I was new to CloudWatch logs.

How It Solves Problems

Helps in avoiding file duplication in buckets.

Makes file movement automatic (no manual copy).

Keeps proper history of file uploads.

In future, this kind of setup can be extended for document processing or tracking.

What I Learned

How S3 event triggers work with Lambda.

Importance of IAM permissions for each service.

How to use DynamoDB for logging and tracking.

Debugging through CloudWatch logs.

Overall confidence in combining AWS services.

Tools & Services Used

AWS S3

AWS Lambda (Python)

AWS DynamoDB

IAM Roles & Policies

CloudWatch for monitoring

How to Run

Create two S3 buckets (source and destination).

Create a DynamoDB table (with primary key as file name).

Write a Lambda function in Python and attach required IAM role.

Add S3 trigger for source bucket.

Upload a file in source bucket and check if it copies + logs correctly.

Future Scope

Can add file versioning in DynamoDB.

Add SNS/Email alerts when new files arrive.

Extend for image/document processing.