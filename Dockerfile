# Dockerfile for Localhost Cybersecurity Training Lab
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and assets
COPY . .

# Initialize and seed database
RUN python database/init_db.py

# Expose port (Host binding will be restricted to 127.0.0.1 in docker run)
EXPOSE 5000

# Run Flask application on localhost
CMD ["python", "app.py"]
