FROM python:3.10-slim

WORKDIR /app

# Cài tool cần thiết
RUN apt-get update && \
    apt-get install -y openssh-client iputils-ping net-tools telnet sed && \
    rm -rf /var/lib/apt/lists/*

# Copy toàn bộ project
COPY . .

# 🔥 FIX CRLF CHO ENTRYPOINT (QUAN TRỌNG NHẤT)
RUN sed -i 's/\r$//' /app/entrypoint.sh

# Tạo thư mục tránh Python crash
RUN mkdir -p /app/logs /app/backups

# Cấp quyền execute
RUN chmod +x /app/entrypoint.sh

# Cài python libs
RUN pip install --no-cache-dir netmiko pyyaml schedule

ENTRYPOINT ["/app/entrypoint.sh"]
