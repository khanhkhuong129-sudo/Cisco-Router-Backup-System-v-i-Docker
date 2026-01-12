#!/bin/sh
set -e

echo "=============================================="
echo "🚀 Starting Multi-Router Backup Service"
echo "=============================================="

# In thông tin môi trường (debug nhẹ)
echo "📦 Python version:"
python --version

echo "📂 Working directory:"
pwd
ls -l /app

# Tạo thư mục cần thiết (TRÁNH PYTHON CRASH)
echo "📁 Ensuring directories exist..."
mkdir -p /app/logs
mkdir -p /app/backups

# Kiểm tra file quan trọng
echo "🔍 Checking required files..."
if [ ! -f /app/backup_multi_router.py ]; then
  echo "❌ backup_multi_router.py NOT FOUND"
  exit 1
fi

if [ ! -f /app/routers.yaml ]; then
  echo "❌ routers.yaml NOT FOUND"
  exit 1
fi

echo "✅ All required files found"

# Chạy service
echo "▶️ Running backup service..."
python /app/backup_multi_router.py

# GIỮ CONTAINER KHÔNG BỊ EXIT
echo "🟢 Backup service finished or running in background"
echo "🕒 Keeping container alive for logs / exec..."
tail -f /dev/null
