# Docker Setup Guide - AI Reel Generator

## 📦 Docker Files Created

1. **Dockerfile** - Container image definition
2. **docker-compose.yml** - Multi-container orchestration
3. **.dockerignore** - Files to exclude from Docker build

---

## 🚀 Quick Start with Docker

### Prerequisites
- Docker installed ([Download Docker](https://www.docker.com/products/docker-desktop))
- Docker Compose installed (included with Docker Desktop)

### 1. Build and Run

```bash
# Build the Docker image
docker-compose build

# Start the containers
docker-compose up

# Or run in detached mode (background)
docker-compose up -d
```

### 2. Access the Application

Open your browser and go to:
```
http://localhost:8000
```

### 3. Stop the Containers

```bash
# Stop containers
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v
```

---

## 🔧 Docker Commands

### View Running Containers
```bash
docker-compose ps
```

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs web

# Follow logs (live)
docker-compose logs -f web
```

### Execute Commands in Container
```bash
# Open shell in container
docker-compose exec web bash

# Run Django commands
docker-compose exec web python manage.py createsuperuser
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py collectstatic
```

### Rebuild After Code Changes
```bash
# Rebuild and restart
docker-compose up --build

# Force rebuild
docker-compose build --no-cache
```

---

## 📁 Volume Management

### Persistent Data
Docker volumes are used to persist data:
- `media_data` - Generated videos and images
- `static_data` - Static files (CSS, JS)

### Backup Volumes
```bash
# Backup media files
docker run --rm -v ai_reel_project_media_data:/data -v $(pwd):/backup alpine tar czf /backup/media_backup.tar.gz -C /data .

# Restore media files
docker run --rm -v ai_reel_project_media_data:/data -v $(pwd):/backup alpine tar xzf /backup/media_backup.tar.gz -C /data
```

---

## 🌐 Environment Variables

Create a `.env` file in the project root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# API Keys
REPLICATE_API_TOKEN=your-replicate-token
OPENAI_API_KEY=your-openai-key
HUGGINGFACE_API_KEY=your-huggingface-key

# Database (if using PostgreSQL)
# DATABASE_URL=postgresql://ai_reel_user:changeme123@db:5432/ai_reel_db
```

---

## 🔄 Production Deployment

### Using PostgreSQL Database

Uncomment the `db` service in `docker-compose.yml` and update Django settings:

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('POSTGRES_DB', 'ai_reel_db'),
        'USER': os.getenv('POSTGRES_USER', 'ai_reel_user'),
        'PASSWORD': os.getenv('POSTGRES_PASSWORD', 'changeme123'),
        'HOST': 'db',
        'PORT': '5432',
    }
}
```

### Using Redis for Caching

Uncomment the `redis` service in `docker-compose.yml` and add to Django settings:

```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://redis:6379/1',
    }
}
```

### Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  web:
    build: .
    command: gunicorn Ai_Reel_Project.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - media_data:/app/media
      - static_data:/app/static
    ports:
      - "8000:8000"
    env_file:
      - .env.production
    environment:
      - DEBUG=False
    restart: always

  nginx:
    image: nginx:alpine
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - static_data:/static
      - media_data:/media
    ports:
      - "80:80"
    depends_on:
      - web
    restart: always

volumes:
  media_data:
  static_data:
```

---

## 🐛 Troubleshooting

### Container Won't Start
```bash
# Check logs
docker-compose logs web

# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

### Permission Issues
```bash
# Fix permissions on Linux/Mac
sudo chown -R $USER:$USER media/ static/
```

### Port Already in Use
```bash
# Change port in docker-compose.yml
ports:
  - "8001:8000"  # Use port 8001 instead
```

### Database Migration Issues
```bash
# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py migrate
```

---

## 📊 Resource Limits

Add resource limits to `docker-compose.yml`:

```yaml
services:
  web:
    # ... other settings ...
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          cpus: '1'
          memory: 2G
```

---

## 🎯 Benefits of Docker Setup

1. **Consistency** - Same environment on all machines
2. **Isolation** - No conflicts with system packages
3. **Easy Setup** - One command to start everything
4. **Scalability** - Easy to add more services
5. **Portability** - Deploy anywhere Docker runs
6. **Version Control** - Infrastructure as code

---

## 📝 Next Steps

1. ✅ Docker setup complete
2. Test the application: `docker-compose up`
3. Access at: http://localhost:8000
4. Create superuser: `docker-compose exec web python manage.py createsuperuser`
5. Deploy to cloud (AWS, GCP, Azure, DigitalOcean)

---

## 🌟 Deployment Options

- **AWS ECS** - Elastic Container Service
- **Google Cloud Run** - Serverless containers
- **Azure Container Instances** - Simple container hosting
- **DigitalOcean App Platform** - Easy deployment
- **Heroku** - Container registry
- **Railway** - Simple Docker deployment

---

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Django Docker Best Practices](https://docs.docker.com/samples/django/)
