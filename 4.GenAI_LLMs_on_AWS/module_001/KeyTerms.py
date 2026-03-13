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

"""
Code Catalyst: Cloud-based development environment for building serverless pipelines and applications
"""
import boto3

client = boto3.client('codecatalyst')
"""
SageMaker Studio: Integrated IDE for machine learning development with access to GPU compute
"""
import sagemaker

# Connect to SageMaker studio  
session = sagemaker.session.Session()

# Access GPU instance 
ml = session.notebook_instance_lifecycle_config.create(
    InstanceType='ml.g4dn.xlarge' # GPU machine
)

print('SageMaker Studio launched for ML development')
"""
Lightsail: Virtual machines for research with flexible access to GPUs
"""
import boto3

# Launch Lightsail instance
client = boto3.client('lightsail')
instance = client.create_instances(
    InstanceNames=['Research-1'],
    AvailabilityZone='us-east-1a',   
    InstanceBundleId='gpu.2xlarge' # GPU bundle  
)

print ('Launched Lightsail research instance')
"""
MLOps: Applying DevOps principles like CI/CD to machine learning model development and deployment
"""
import sagemaker
from sagemaker.sklearn.estimator import SKLearn

# Containerize scikit-learn model
sklearn_estimator = SKLearn(
    entry_point='train.py',
    role=sagemaker.get_execution_role(),
    train_instance_type='ml.m5.large',
    framework_version='0.23-1'
)

# CI/CD pipeline for model building and deployment 
sklearn_estimator.fit().deploy()

print('MLOps pipeline complete!')

"""
Rust Bindings: Libraries to interface Rust code with other frameworks like PyTorch
"""
// Bindings to call PyTorch from Rust
use rust_bert::pytorch;

let x = pytorch::zeros(2, 3);
println!("PyTorch tensor: {:?}", x);
"""
Hugging Face Candle: Rust library to run and deploy large language models
"""
use candle_core::{Device, Tensor};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let device = Device::Cpu;

    let a = Tensor::randn(0f32, 1., (2, 3), &device)?;
    let b = Tensor::randn(0f32, 1., (3, 4), &device)?;

    let c = a.matmul(&b)?;
    println!("{c}");
    Ok(())
}
"""
Lorax: Tool for running large batch AI workloads across cloud providers
"""
model=mistralai/Mistral-7B-Instruct-v0.1
volume=$PWD/data

docker run --gpus all --shm-size 1g -p 8080:80 -v $volume:/data \
    ghcr.io/predibase/lorax:latest --model-id $model
