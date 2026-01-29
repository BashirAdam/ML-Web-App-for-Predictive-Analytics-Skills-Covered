# AWS Deployment Guide

## Overview

This guide covers deploying the Tech Salary Predictor on AWS using the free tier.

## Architecture

```
┌─────────────────────────────────┐
│   CloudFront (CDN)              │
│   Static Frontend Distribution  │
└────────────────┬────────────────┘
                 │
┌────────────────▼────────────────┐
│   Application Load Balancer     │
│   (HTTP/HTTPS routing)          │
└────────────────┬────────────────┘
                 │
┌────────────────▼────────────────┐
│   EC2 Instance (t2.micro)       │
│   - Backend API (FastAPI)       │
│   - ML Model                    │
└────────────────┬────────────────┘
                 │
┌────────────────▼────────────────┐
│   RDS PostgreSQL (db.t3.micro)  │
│   (Optional - for predictions)  │
└─────────────────────────────────┘
```

## Prerequisites

1. AWS Account with free tier eligible
2. AWS CLI configured locally
3. Docker and Docker Compose installed

## Step 1: Prepare AWS Environment

### Create IAM User (Optional but recommended)

```bash
aws iam create-user --user-name salary-predictor-dev
aws iam attach-user-policy --user-name salary-predictor-dev \
  --policy-arn arn:aws:iam::aws:policy/EC2FullAccess
aws iam attach-user-policy --user-name salary-predictor-dev \
  --policy-arn arn:aws:iam::aws:policy/RDSFullAccess
aws iam attach-user-policy --user-name salary-predictor-dev \
  --policy-arn arn:aws:iam::aws:policy/S3FullAccess
```

### Create VPC and Security Groups

```bash
# Create VPC
aws ec2 create-vpc --cidr-block 10.0.0.0/16

# Create Security Group
aws ec2 create-security-group \
  --group-name salary-predictor-sg \
  --description "Security group for Salary Predictor" \
  --vpc-id <your-vpc-id>

# Allow HTTP, HTTPS, SSH
aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp --port 22 --cidr 0.0.0.0/0

aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp --port 80 --cidr 0.0.0.0/0

aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp --port 443 --cidr 0.0.0.0/0

aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp --port 8000 --cidr 0.0.0.0/0
```

## Step 2: Launch EC2 Instance

```bash
# Create key pair
aws ec2 create-key-pair --key-name salary-predictor-key \
  --query 'KeyMaterial' --output text > salary-predictor-key.pem
chmod 400 salary-predictor-key.pem

# Launch EC2 instance (t2.micro - free tier eligible)
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \
  --instance-type t2.micro \
  --key-name salary-predictor-key \
  --security-group-ids <sg-id> \
  --subnet-id <subnet-id> \
  --region us-east-1
```

## Step 3: SSH into Instance and Setup

```bash
# SSH into instance
ssh -i salary-predictor-key.pem ec2-user@<instance-ip>

# Update system
sudo yum update -y
sudo yum install -y docker git curl
sudo usermod -a -G docker ec2-user

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" \
  -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Start Docker
sudo systemctl start docker
sudo systemctl enable docker
```

## Step 4: Deploy Application

```bash
# Clone repository
git clone <repository-url>
cd salary-predictor

# Build and run with Docker Compose
docker-compose up -d

# Check logs
docker-compose logs -f backend
```

## Step 5: Configure Domain (Optional)

```bash
# In Route 53, create A record pointing to your EC2 instance's Elastic IP
```

## Step 6: Setup SSL/TLS with Certbot

```bash
# Install Certbot
sudo yum install -y certbot

# Get certificate
sudo certbot certonly --standalone -d your-domain.com

# Update backend configuration to use HTTPS
```

## Monitoring

### CloudWatch

```bash
# View CloudWatch logs
aws logs describe-log-groups
aws logs tail /aws/ec2/salary-predictor --follow
```

### Performance Metrics

```bash
# Get EC2 metrics
aws cloudwatch get-metric-statistics \
  --namespace AWS/EC2 \
  --metric-name CPUUtilization \
  --dimensions Name=InstanceId,Value=<instance-id> \
  --start-time 2024-01-20T00:00:00Z \
  --end-time 2024-01-21T00:00:00Z \
  --period 300 \
  --statistics Average,Maximum
```

## Cost Optimization

1. **Use t2.micro** (1GB RAM, 1 vCPU) - Free tier eligible
2. **Stop instance** when not in use
3. **Use S3** for static frontend files
4. **CloudFront** for CDN - 50GB free data transfer
5. **Monitor with CloudWatch** - Free tier includes basic monitoring

## Cleanup

```bash
# Terminate EC2 instance
aws ec2 terminate-instances --instance-ids <instance-id>

# Delete security group
aws ec2 delete-security-group --group-id <sg-id>

# Delete VPC
aws ec2 delete-vpc --vpc-id <vpc-id>
```

## Troubleshooting

### Model not found
- Ensure `ml_model/models/salary_model.pkl` exists
- Train model before deployment: `cd ml_model && python src/train.py`

### Memory issues
- t2.micro has 1GB RAM - monitor with `free -h`
- Consider upgrading to t2.small if needed

### Port conflicts
- Check open ports: `sudo netstat -tulpn`
- Kill process: `sudo fuser -k 8000/tcp`

## Security Best Practices

1. Use IAM roles instead of access keys
2. Enable VPC Flow Logs
3. Use Security Groups for network access
4. Enable CloudTrail for audit logging
5. Use AWS Secrets Manager for sensitive data
6. Regular security updates

## Additional Resources

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [AWS Free Tier](https://aws.amazon.com/free/)
- [Docker on AWS](https://aws.amazon.com/docker/)
