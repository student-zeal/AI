#!/bin/bash

echo "Starting dependency installation..."

# Install Python dependencies
echo "Installing Python packages..."
pip install --no-cache-dir -r requirements.txt

# Install Server dependencies
echo "Installing Node.js server packages..."
cd server && npm install && cd ..

# Install Client dependencies
echo "Installing Node.js client packages..."
cd client && npm install && cd ..

echo "✅ All dependencies installed successfully!"
