# Deployment Guide

## Prerequisites

- Docker and Docker Compose installed
- Domain name configured
- SSL certificates (Let's Encrypt recommended)
- OpenAI API key
- Cloud provider account (AWS, GCP, or Azure)

## Production Deployment

### 1. Environment Configuration

Copy the production environment template:

```bash
cp .env.prod.example .env.prod
```

Edit `.env.prod` with your production values:

- Set secure passwords for database
- Generate strong JWT secret keys
- Add your OpenAI API key
- Configure your domain names
- Set up monitoring credentials (Sentry, etc.)

### 2. SSL Certificates

Generate SSL certificates using Let's Encrypt:

```bash
# Install certbot
sudo apt-get install certbot

# Generate certificates
sudo certbot certonly --standalone -d yourdomain.com -d www.yourdomain.com

# Copy certificates to nginx directory
sudo cp /etc/letsencrypt/live/yourdomain.com/fullchain.pem nginx/ssl/cert.pem
sudo cp /etc/letsencrypt/live/yourdomain.com/privkey.pem nginx/ssl/key.pem
```

### 3. Build and Deploy

```bash
# Build production images
docker-compose -f docker-compose.prod.yml build

# Start all services
docker-compose -f docker-compose.prod.yml up -d

# Check service status
docker-compose -f docker-compose.prod.yml ps

# View logs
docker-compose -f docker-compose.prod.yml logs -f
```

### 4. Database Migration

Run database migrations:

```bash
# Enter backend container
docker-compose -f docker-compose.prod.yml exec backend bash

# Run migrations
alembic upgrade head

# Exit container
exit
```

### 5. Verify Deployment

Check health endpoints:

```bash
# Backend health
curl https://api.yourdomain.com/health

# Frontend
curl https://yourdomain.com
```

## Cloud Deployment

### AWS Deployment

1. **EC2 Instance**
   - Launch Ubuntu 22.04 LTS instance
   - Configure security groups (ports 80, 443, 22)
   - Attach IAM role with necessary permissions

2. **RDS PostgreSQL**
   - Create PostgreSQL instance
   - Configure VPC security groups
   - Update environment variables with RDS endpoint

3. **S3 for Static Assets**
   - Create S3 bucket
   - Configure CloudFront CDN
   - Update nginx configuration for CDN

4. **Elastic Beanstalk Alternative**
   - Create EB application
   - Upload Docker Compose file
   - Configure environment variables

### GCP Deployment

1. **Compute Engine**
   - Create VM instance
   - Configure firewall rules
   - Deploy using Docker Compose

2. **Cloud SQL**
   - Create PostgreSQL instance
   - Configure connection
   - Update environment variables

3. **Cloud Run Alternative**
   - Containerize services
   - Deploy to Cloud Run
   - Configure load balancer

### Azure Deployment

1. **Azure VM**
   - Create Ubuntu VM
   - Configure Network Security Groups
   - Deploy with Docker Compose

2. **Azure Database for PostgreSQL**
   - Create PostgreSQL server
   - Configure firewall
   - Update connection string

## Monitoring

### Application Monitoring

Set up monitoring with:

1. **Sentry** (Error tracking)
   - Add SENTRY_DSN to environment
   - Install Sentry SDK in backend/frontend

2. **Prometheus + Grafana** (Metrics)
   - Deploy Prometheus container
   - Configure metrics endpoints
   - Set up Grafana dashboards

3. **Log Aggregation**
   - Use ELK Stack or CloudWatch
   - Configure log shipping
   - Set up alerts

### Health Checks

Monitor service health:

```bash
# Check all services
docker-compose -f docker-compose.prod.yml ps

# Check backend health
curl https://api.yourdomain.com/health

# Check database connection
docker-compose -f docker-compose.prod.yml exec postgres pg_isready
```

## Scaling

### Horizontal Scaling

1. **Load Balancer**
   - Configure nginx as load balancer
   - Add multiple backend instances
   - Use Redis for session sharing

2. **Database Scaling**
   - Enable read replicas
   - Configure connection pooling
   - Use Redis for caching

3. **Auto-scaling**
   - Configure cloud auto-scaling groups
   - Set up scaling policies
   - Monitor resource usage

## Backup Strategy

### Database Backups

```bash
# Automated backup script
docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U ai_cofounder ai_cofounder > backup.sql

# Restore backup
docker-compose -f docker-compose.prod.yml exec -T postgres psql -U ai_cofounder ai_cofounder < backup.sql
```

### Volume Backups

```bash
# Backup volumes
docker run --rm -v ai-cofounder_postgres_data:/data -v $(pwd):/backup alpine tar czf /backup/postgres_backup.tar.gz /data
```

## Security

### Security Checklist

- [ ] Change all default passwords
- [ ] Enable SSL/TLS
- [ ] Configure firewall rules
- [ ] Set up rate limiting
- [ ] Enable CORS properly
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Enable audit logging
- [ ] Configure fail2ban
- [ ] Set up intrusion detection

### Security Headers

The nginx configuration includes:
- X-Frame-Options
- X-Content-Type-Options
- X-XSS-Protection
- Strict-Transport-Security

## Troubleshooting

### Common Issues

1. **Database Connection Failed**
   - Check postgres container is running
   - Verify DATABASE_URL in environment
   - Check network connectivity

2. **SSL Certificate Errors**
   - Verify certificate paths in nginx.conf
   - Check certificate expiration
   - Ensure proper permissions

3. **High Memory Usage**
   - Check Docker resource limits
   - Monitor container logs
   - Scale horizontally if needed

### Logs

```bash
# View all logs
docker-compose -f docker-compose.prod.yml logs

# View specific service logs
docker-compose -f docker-compose.prod.yml logs backend
docker-compose -f docker-compose.prod.yml logs frontend

# Follow logs
docker-compose -f docker-compose.prod.yml logs -f backend
```

## Maintenance

### Regular Tasks

1. **Weekly**
   - Check disk space
   - Review error logs
   - Monitor performance metrics

2. **Monthly**
   - Update dependencies
   - Review security patches
   - Test backup restoration

3. **Quarterly**
   - Security audit
   - Performance optimization
   - Cost review

### Updates

```bash
# Pull latest images
docker-compose -f docker-compose.prod.yml pull

# Rebuild and restart
docker-compose -f docker-compose.prod.yml up -d --build

# Run migrations
docker-compose -f docker-compose.prod.yml exec backend alembic upgrade head
```

## Cost Optimization

1. **Use reserved instances** for predictable workloads
2. **Enable auto-scaling** to handle traffic spikes
3. **Monitor resource usage** and right-size instances
4. **Use spot instances** for non-critical workloads
5. **Optimize database queries** to reduce compute costs
