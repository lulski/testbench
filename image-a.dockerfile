# Dockerfile for container-a (main application)
# This container reads files from the shared directory and processes them

FROM python:3.11-alpine

# Set working directory
WORKDIR /app

# Copy application script
COPY app.py .

# Install required packages
RUN pip install --no-cache-dir requests

# Keep the container running
CMD ["python3", "app.py"]