# GCP Deployment Guide

## Overview

This guide covers deploying the Tech Salary Predictor on Google Cloud Platform using the free trial.

## Architecture

```
┌──────────────────────────────────┐
│   Cloud CDN                      │
│   (Static Frontend Distribution) │
└────────────────┬─────────────────┘
                 │
┌────────────────▼─────────────────┐
│   Cloud Load Balancer            │
│   (Global HTTP(S) Load Balancing)│
└────────────────┬─────────────────┘
                 │
┌────────────────▼─────────────────┐
│   Cloud Run (Serverless)         │
│   - Backend API (FastAPI)        │
│   - ML Model                     │
└────────────────┬─────────────────┘
                 │
┌────────────────▼─────────────────┐
│   Cloud SQL (PostgreSQL)         │
│   (Optional - for predictions)   │
└──────────────────────────────────┘
```

## Prerequisites

1. Google Cloud Account with free trial credits
2. Google Cloud SDK (gcloud CLI) installed
3. Docker installed
4. Project configured in GCP

## Step 1: Setup GCP Project

```bash
# Set project
gcloud config set project YOUR_PROJECT_ID

# Enable required services
gcloud services enable \
  cloudrun.googleapis.com \
  cloudbuild.googleapis.com \
  containerregistry.googleapis.com \
  compute.googleapis.com \
  sql-component.googleapis.com

# Set default region
gcloud config set compute/region us-central1
```

## Step 2: Create Container Image

```bash
# Build Docker image locally
docker build -t gcr.io/YOUR_PROJECT_ID/salary-predictor:latest .

# Push to Google Container Registry
docker push gcr.io/YOUR_PROJECT_ID/salary-predictor:latest
```

Or use Cloud Build:

```bash
# Build using Cloud Build (no local Docker required)
gcloud builds submit \
  --tag gcr.io/YOUR_PROJECT_ID/salary-predictor:latest
```

## Step 3: Deploy to Cloud Run

```bash
# Deploy to Cloud Run
gcloud run deploy salary-predictor \
  --image gcr.io/YOUR_PROJECT_ID/salary-predictor:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 512Mi \
  --timeout 300 \
  --set-env-vars LOG_LEVEL=INFO

# Get service URL
gcloud run services list
```

## Step 4: Deploy Frontend to Cloud Storage

```bash
# Create Cloud Storage bucket
gsutil mb gs://YOUR_PROJECT_ID-frontend

# Build frontend
cd frontend
npm install
npm run build

# Upload to Cloud Storage
gsutil -m cp -r dist/* gs://YOUR_PROJECT_ID-frontend/

# Make bucket public (optional for public access)
gsutil iam ch serviceAccount:YOUR_PROJECT_ID@cloudservices.gserviceaccount.com:objectViewer \
  gs://YOUR_PROJECT_ID-frontend
```

## Step 5: Setup Cloud CDN

```bash
# Create Cloud CDN backend
gcloud compute backend-buckets create salary-predictor-backend \
  --gcs-bucket-name=YOUR_PROJECT_ID-frontend \
  --enable-cdn

# Create URL map
gcloud compute url-maps create salary-predictor-lb \
  --default-backend-bucket=salary-predictor-backend

# Create HTTP(S) proxy
gcloud compute target-https-proxies create salary-predictor-https \
  --url-map=salary-predictor-lb \
  --ssl-certificates=YOUR_CERTIFICATE

# Create forwarding rule
gcloud compute forwarding-rules create salary-predictor-lb \
  --global \
  --target-https-proxy=salary-predictor-https \
  --address=RESERVED_IP \
  --ports=443
```

## Step 6: Configure Domain

```bash
# Reserve static IP
gcloud compute addresses create salary-predictor-ip --global

# Get reserved IP
gcloud compute addresses describe salary-predictor-ip --global

# Point domain to IP in DNS provider
```

## Step 7: Setup Cloud SQL (Optional)

```bash
# Create Cloud SQL instance
gcloud sql instances create salary-predictor-db \
  --database-version=POSTGRES_13 \
  --tier=db-f1-micro \
  --region=us-central1

# Create database
gcloud sql databases create salaries \
  --instance=salary-predictor-db

# Get connection name
gcloud sql instances describe salary-predictor-db --format='value(connectionName)'
```

## Monitoring and Logging

### View Logs

```bash
# Real-time logs from Cloud Run
gcloud run logs read salary-predictor --limit 50 --follow

# View logs in Cloud Logging
gcloud logging read \
  "resource.type=cloud_run_revision AND resource.labels.service_name=salary-predictor" \
  --limit 50 \
  --format json
```

### Set up Alerts

```bash
# Create alert policy for high error rate
gcloud monitoring policies create \
  --notification-channels=CHANNEL_ID \
  --display-name="Salary Predictor High Error Rate"
```

### Performance Metrics

```bash
# View Cloud Run metrics
gcloud monitoring metrics-descriptors list \
  --filter="resource.type=cloud_run_revision"

# Get specific metric
gcloud monitoring time-series list \
  --filter='resource.type="cloud_run_revision"' \
  --format=json
```

## Cost Optimization

1. **Cloud Run** - Free tier includes:
   - 2 million requests/month
   - 360,000 GB-seconds/month
   - 180,000 vCPU-seconds/month

2. **Cloud Storage** - Free tier includes:
   - 5GB storage
   - 1GB/month egress to internet

3. **Cloud CDN** - $0.12/GB (first 1TB)

4. **Cloud SQL** - Free tier includes:
   - 10GB storage
   - Single shared instance

## Scaling

```bash
# Update service with autoscaling
gcloud run services update salary-predictor \
  --min-instances=1 \
  --max-instances=100 \
  --region=us-central1
```

## Continuous Deployment

### Setup Cloud Build Trigger

```bash
# Create build trigger
gcloud builds triggers create github \
  --name=salary-predictor-ci \
  --repo-name=salary-predictor \
  --repo-owner=YOUR_GITHUB_USERNAME \
  --branch-pattern="^main$" \
  --build-config=cloudbuild.yaml
```

### Create cloudbuild.yaml

```yaml
steps:
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/salary-predictor:latest', '.']
  
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/salary-predictor:latest']
  
  - name: 'gcr.io/cloud-builders/gke-deploy'
    args: ['run', '--filename', '.', '--image', 'gcr.io/$PROJECT_ID/salary-predictor:latest', '--location', 'us-central1']

images:
  - 'gcr.io/$PROJECT_ID/salary-predictor:latest'
```

## Troubleshooting

### Service not accessible
```bash
# Check service status
gcloud run services describe salary-predictor

# Check logs for errors
gcloud run logs read salary-predictor --limit 100
```

### Memory issues
```bash
# Increase memory allocation
gcloud run services update salary-predictor \
  --memory=1Gi \
  --region=us-central1
```

### Deployment failed
```bash
# Check build logs
gcloud builds list
gcloud builds log BUILD_ID
```

## Security Best Practices

1. **IAM Roles** - Use least privilege
2. **VPC Service Controls** - Restrict access
3. **Secret Manager** - Store sensitive data
4. **Cloud Armor** - DDoS protection
5. **Audit Logging** - Monitor access

```bash
# Enable audit logging
gcloud logging write audit \
  --severity=WARNING \
  "Deployment to Cloud Run completed"
```

## Cleanup

```bash
# Delete Cloud Run service
gcloud run services delete salary-predictor --region=us-central1

# Delete storage bucket
gsutil -m rm -r gs://YOUR_PROJECT_ID-frontend

# Delete Cloud SQL instance
gcloud sql instances delete salary-predictor-db
```

## Additional Resources

- [Cloud Run Documentation](https://cloud.google.com/run/docs)
- [Google Cloud Free Tier](https://cloud.google.com/free)
- [Cloud Run Pricing](https://cloud.google.com/run/pricing)
- [Docker to Cloud Run](https://cloud.google.com/run/docs/quickstarts/build-and-deploy)
