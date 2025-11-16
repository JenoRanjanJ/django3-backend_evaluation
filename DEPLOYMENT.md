# Deployment Guide - School Management System

## 🚀 Production Deployment

### Prerequisites
- Python 3.9+
- PostgreSQL (recommended for production)
- Gunicorn
- Nginx (optional, for reverse proxy)
- SSL certificate (for HTTPS)

---

## 🔧 Step-by-Step Deployment

### 1. Prepare Server
```bash
# Update system packages
sudo apt update
sudo apt upgrade -y

# Install dependencies
sudo apt install -y python3-pip python3-venv postgresql postgresql-contrib nginx

# Create application directory
sudo mkdir -p /opt/school_management
cd /opt/school_management
```

### 2. Clone/Setup Project
```bash
# Clone or copy project files
# Example: git clone <repo> .

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

### 3. Setup Database
```bash
# Create PostgreSQL database
sudo -u postgres psql
CREATE DATABASE school_db;
CREATE USER school_user WITH PASSWORD 'strong_password';
ALTER ROLE school_user SET client_encoding TO 'utf8';
ALTER ROLE school_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE school_user SET default_transaction_deferrable TO on;
ALTER ROLE school_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE school_db TO school_user;
\q
```

### 4. Update Django Settings
```python
# school_management/settings.py

# Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'school_db',
        'USER': 'school_user',
        'PASSWORD': 'strong_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Security settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
}

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = '/opt/school_management/staticfiles/'
STATICFILES_DIRS = ['/opt/school_management/static/']

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = '/opt/school_management/media/'

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/opt/school_management/logs/django.log',
        },
    },
    'root': {
        'handlers': ['file'],
        'level': 'ERROR',
    },
}
```

### 5. Create .env File
```bash
# Create production environment file
cat > /opt/school_management/.env << EOF
DEBUG=False
SECRET_KEY=your-very-secret-key-change-this
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://school_user:strong_password@localhost:5432/school_db
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
TIME_ZONE=Asia/Kolkata
EOF
```

### 6. Prepare Application
```bash
cd /opt/school_management
source venv/bin/activate

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Create sample data (optional)
python manage.py create_sample_data
```

### 7. Setup Gunicorn
```bash
# Create Gunicorn socket file
sudo nano /etc/systemd/system/gunicorn.socket
```

```ini
[Unit]
Description=gunicorn socket
Before=gunicorn.service

[Socket]
ListenStream=/run/gunicorn.sock

[Install]
WantedBy=sockets.target
```

```bash
# Create Gunicorn service file
sudo nano /etc/systemd/system/gunicorn.service
```

```ini
[Unit]
Description=gunicorn daemon for school management
Requires=gunicorn.socket
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/opt/school_management
ExecStart=/opt/school_management/venv/bin/gunicorn \
    --workers 3 \
    --worker-class sync \
    --bind unix:/run/gunicorn.sock \
    school_management.wsgi:application
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start Gunicorn
sudo systemctl daemon-reload
sudo systemctl start gunicorn.socket
sudo systemctl start gunicorn.service
sudo systemctl enable gunicorn.service
```

### 8. Setup Nginx
```bash
# Create Nginx configuration
sudo nano /etc/nginx/sites-available/school_management
```

```nginx
upstream gunicorn {
    server unix:/run/gunicorn.sock;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    client_max_body_size 20M;

    location = /favicon.ico {
        access_log off;
        log_not_found off;
    }

    location /static/ {
        alias /opt/school_management/staticfiles/;
    }

    location /media/ {
        alias /opt/school_management/media/;
    }

    location / {
        proxy_pass http://gunicorn;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/school_management /etc/nginx/sites-enabled/

# Test Nginx configuration
sudo nginx -t

# Start Nginx
sudo systemctl restart nginx
sudo systemctl enable nginx
```

### 9. Setup SSL Certificate (Let's Encrypt)
```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renew certificates
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### 10. Setup Backups
```bash
# Create backup script
sudo nano /opt/school_management/backup.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/opt/school_management/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_NAME="school_db"
DB_USER="school_user"

mkdir -p $BACKUP_DIR

# Backup database
sudo -u postgres pg_dump $DB_NAME > $BACKUP_DIR/db_backup_$TIMESTAMP.sql

# Backup media files
tar -czf $BACKUP_DIR/media_backup_$TIMESTAMP.tar.gz /opt/school_management/media/

# Keep only last 7 days of backups
find $BACKUP_DIR -name "*.sql" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed at $(date)"
```

```bash
# Make executable
sudo chmod +x /opt/school_management/backup.sh

# Setup cron job (daily at 2 AM)
sudo crontab -e
# Add: 0 2 * * * /opt/school_management/backup.sh
```

### 11. Setup Monitoring
```bash
# Install monitoring tools
sudo apt install -y supervisor

# Create supervisor configuration
sudo nano /etc/supervisor/conf.d/school_management.conf
```

```ini
[program:school_management]
command=/opt/school_management/venv/bin/gunicorn --workers 3 --bind unix:/run/gunicorn.sock school_management.wsgi:application
directory=/opt/school_management
user=www-data
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/opt/school_management/logs/supervisord.log
```

---

## 🔐 Security Checklist

- [ ] Change SECRET_KEY in settings
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Enable HTTPS/SSL
- [ ] Set secure cookie flags
- [ ] Configure CORS (if needed)
- [ ] Setup regular backups
- [ ] Monitor error logs
- [ ] Update dependencies regularly
- [ ] Use strong database password
- [ ] Restrict file permissions
- [ ] Configure firewall
- [ ] Setup fail2ban for SSH
- [ ] Enable 2FA for admin panel
- [ ] Setup email notifications

---

## 📊 Monitoring & Maintenance

### Monitor Application
```bash
# Check Gunicorn status
sudo systemctl status gunicorn

# View Gunicorn logs
sudo journalctl -u gunicorn -n 50

# Check Nginx status
sudo systemctl status nginx

# View Nginx logs
sudo tail -f /var/log/nginx/error.log
```

### Database Maintenance
```bash
# Login to PostgreSQL
sudo -u postgres psql school_db

# Check database size
SELECT pg_size_pretty(pg_database_size('school_db'));

# Vacuum database
VACUUM ANALYZE;
```

### Performance Tuning
```bash
# Update Gunicorn workers based on CPU cores
# Formula: (2 × CPU Cores) + 1
# Example for 4-core server: 9 workers

# Update database connection pooling
# Consider using PgBouncer for high-traffic scenarios

# Enable caching
# Implement Redis for session caching
```

---

## 🆘 Troubleshooting

### Gunicorn Not Starting
```bash
# Check logs
sudo journalctl -u gunicorn -n 20

# Verify socket permissions
ls -la /run/gunicorn.sock

# Restart service
sudo systemctl restart gunicorn
```

### Nginx 502 Bad Gateway
```bash
# Check Gunicorn is running
sudo systemctl status gunicorn

# Check socket exists
ls -la /run/gunicorn.sock

# Restart both services
sudo systemctl restart gunicorn nginx
```

### Database Connection Issues
```bash
# Test connection
sudo -u postgres psql -d school_db

# Check PostgreSQL status
sudo systemctl status postgresql

# View PostgreSQL logs
sudo tail -f /var/log/postgresql/postgresql.log
```

### Static Files Not Loading
```bash
# Recollect static files
python manage.py collectstatic --noinput --clear

# Check permissions
sudo chown -R www-data:www-data /opt/school_management/staticfiles

# Restart Nginx
sudo systemctl restart nginx
```

---

## 📈 Scaling Options

### Horizontal Scaling
- Use multiple Gunicorn workers
- Implement load balancing with HAProxy or Nginx
- Use separate server for database
- Consider CDN for static files

### Database Optimization
- Add database indexes
- Use connection pooling (PgBouncer)
- Consider read replicas
- Monitor query performance

### Caching Strategy
- Implement Redis for session storage
- Cache database queries
- Use browser caching
- Implement CDN for static assets

---

## 📚 Additional Resources

- [Django Deployment Guide](https://docs.djangoproject.com/en/5.2/howto/deployment/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Let's Encrypt Guide](https://letsencrypt.org/getting-started/)

---

**Last Updated**: November 16, 2025
**Version**: 1.0.0
