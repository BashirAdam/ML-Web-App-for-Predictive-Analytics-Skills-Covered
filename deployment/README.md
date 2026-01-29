# Deployment Guides

This directory contains deployment guides for different cloud platforms.

## Supported Platforms

### 1. AWS (Amazon Web Services)
**Guide:** [aws_deploy.md](./aws_deploy.md)

- **Compute:** EC2 (t2.micro - free tier)
- **Database:** RDS PostgreSQL
- **CDN:** CloudFront
- **Services:** S3, Route 53, CloudWatch

**Best for:** High availability, enterprise applications

### 2. GCP (Google Cloud Platform)
**Guide:** [gcp_deploy.md](./gcp_deploy.md)

- **Compute:** Cloud Run (Serverless)
- **Database:** Cloud SQL
- **CDN:** Cloud CDN
- **Services:** Cloud Storage, Cloud Load Balancer

**Best for:** Serverless applications, easy scaling

## Quick Start Comparison

| Feature | AWS | GCP |
|---------|-----|-----|
| **Free Tier VM** | t2.micro | Not available |
| **Serverless** | Lambda | Cloud Run ✓ |
| **Free Egress** | 1GB/month | 1GB/month |
| **Setup Complexity** | Medium | Easy |
| **Cost Predictability** | Very Good | Excellent |
| **Cold Start** | Lambda | Cloud Run ~1s |

## Local Development

### Prerequisites
- Docker
- Docker Compose
- Python 3.10+
- Node.js 18+

### Setup

```bash
# Build images and start services
docker-compose up -d

# Train ML model
docker-compose exec backend python ml_model/src/train.py

# Stop services
docker-compose down
```

### Services
- **Backend API:** http://localhost:8000
- **Frontend:** http://localhost:5173
- **API Docs:** http://localhost:8000/docs

## Production Checklist

- [ ] Train and validate ML model
- [ ] Set up environment variables
- [ ] Configure CORS for frontend
- [ ] Setup SSL/TLS certificates
- [ ] Enable monitoring and logging
- [ ] Configure auto-scaling
- [ ] Setup database backups
- [ ] Implement rate limiting
- [ ] Setup health checks
- [ ] Configure disaster recovery

## Monitoring

### Key Metrics

1. **API Performance**
   - Response time (target: <500ms)
   - Request rate (RPS)
   - Error rate (target: <0.1%)

2. **ML Model**
   - Prediction latency
   - Model accuracy on validation set
   - Input validation failures

3. **Infrastructure**
   - CPU utilization
   - Memory usage
   - Disk space
   - Network bandwidth

### Alerting

Set up alerts for:
- High error rates (>1%)
- Slow response times (>1s)
- High memory usage (>80%)
- Database connection failures

## Logging

All services log to:
- Console (stdout/stderr)
- Cloud Logging (AWS CloudWatch / GCP Cloud Logging)
- Local files (backend: `./backend/logs/`)

### Log Levels
- DEBUG: Detailed debugging information
- INFO: General information (default)
- WARNING: Warning messages
- ERROR: Error messages
- CRITICAL: Critical errors

## Cost Estimation

### AWS (Monthly)
- EC2 t2.micro: ~$9.50 (free for 12 months)
- RDS db.t3.micro: ~$10-15
- CloudFront: ~$5-20 (depending on traffic)
- **Total:** Free for first 12 months

### GCP (Monthly)
- Cloud Run: ~$0-5 (generous free tier)
- Cloud Storage: ~$0-2 (5GB free)
- Cloud SQL: ~$0-10 (shared instance free)
- Cloud CDN: ~$0-10 (depending on traffic)
- **Total:** ~$0-5 for most projects

## Support & Documentation

- [AWS Docs](https://docs.aws.amazon.com/)
- [GCP Docs](https://cloud.google.com/docs)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)

## Troubleshooting

Common issues and solutions are included in each platform-specific guide.

## Updates and Maintenance

### Regular Tasks
- Monitor costs and usage
- Update dependencies
- Review and optimize logs
- Backup database (daily)
- Update SSL certificates (if applicable)

### Quarterly Tasks
- Security audit
- Performance optimization
- Cost review
- Disaster recovery test

---

**Last Updated:** January 2026
