"""
- Infrastructure-as-a-Service (IaaS): Low level cloud service model that provides fundamental compute, storage, networking resources. Examples on AWS: EC2, S3, VPC.

"""
import boto3

# Create an EC2 instance 
ec2 = boto3.resource('ec2')
instance = ec2.create_instances(
    ImageId='ami-0c55b159cbfafe1f0',
    InstanceType='t2.micro',
    MaxCount=1,
    MinCount=1
)

# Store file in S3 bucket
s3 = boto3.client('s3')  
s3.upload_file('data.csv', 'mybucket', 'data/data.csv')

# Create a VPC 
ec2 = boto3.client('ec2')
vpc = ec2.create_vpc(CidrBlock='10.0.0.0/16')

"""
Platform-as-a-Service (PaaS): Provides platforms and tools for application development, deployment, management without managing servers. Examples on AWS: Elastic Beanstalk, Lambda, AppRunner.
"""
import boto3  

# Deploy app on Elastic Beanstalk
elastic_beanstalk = boto3.client('elasticbeanstalk')
response = elastic_beanstalk.create_application_version(
    ApplicationName='my-app', 
    VersionLabel='v1',
    SourceBundle={
        # zipped code
    }  
)

# Run Lambda function 
lambda_client = boto3.client('lambda')
response = lambda_client.invoke(
    FunctionName='myfunction',
    Payload=json.dumps({
        # event data
    })
)
"""
Software-as-a-Service (SaaS): Ready to use cloud applications accessed over the internet. Examples: Salesforce, Office 365, Slack.

Hybrid Cloud: Combination of on-premises infrastructure with public cloud providers. Provides flexibility, security, and control.
"""
# Hybrid cloud uses orchestration to manage across environments 

# Copy data from on-prem database to S3  
$ aws s3 cp my_db_data s3://bucket/database_backup --recursive 

# Start EC2 instance to run analysis on data 
$ aws ec2 run-instances # etc...

# Copy outputs back to on-prem
$ aws s3 cp s3://bucket/analysis onprem_folder --recursive