#!/usr/bin/env bash
# Build script for AI Reel Generator Django application

set -e

echo "Building AI Reel Generator..."

# Install Python dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate --noinput

echo "Build completed successfully!"
