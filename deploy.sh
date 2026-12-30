#!/bin/bash
set -e

echo "Building image..."
docker build -t homework-api .

echo "Removing old container..."
docker rm -f homework-api

echo "Starting container..."
docker run -d --name homework-api -p 8000:8000 homework-api

docker ps
echo "Open http://localhost:8000/docs"
