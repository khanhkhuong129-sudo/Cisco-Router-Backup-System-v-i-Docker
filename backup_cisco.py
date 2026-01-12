# backup_cisco.py
import os
import schedule
import time
from datetime import datetime
from netmiko import ConnectHandler
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/app/logs/backup.log'),
        logging.StreamHandler()
    ]
)

ROUTER_CONFIG = {
    'device_type': 'cisco_ios_telnet',
    'host': os.getenv('ROUTER_HOST', 'cisco-router-sim'),
    'port': int(os.getenv('ROUTER_PORT', '23')),
    'username': os.getenv('ROUTER_USERNAME', 'admin'),
    'password': os.getenv('ROUTER_PASSWORD', 'cisco123'),
    'secret': os.getenv('ENABLE_PASSWORD', 'cisco123'),
    'timeout': 30,
}

BACKUP_DIR = '/app/backups'

def backup_cisco_config():
    """Backup Cisco router configuration"""
    try:
        logging.info("🔄 Bắt đầu backup router...")
        
        # Kết nối tới router
        logging.info(f"📡 Đang kết nối tới {ROUTER_CONFIG['host']}...")
        connection = ConnectHandler(**ROUTER_CONFIG)
        connection.enable()
        
        # Lấy running-config
        logging.info("📥 Đang lấy running-config...")
        running_config = connection.send_command('show running-config')
        
        # Lấy startup-config
        logging.info("📥 Đang lấy startup-config...")
        startup_config = connection.send_command('show startup-config')
        
        # Lấy thông tin version
        logging.info("📥 Đang lấy version info...")
        version_info = connection.send_command('show version')
        
        # Đóng kết nối
        connection.disconnect()
        logging.info("✅ Đã ngắt kết nối router")
        
        # Tạo timestamp cho backup
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        hostname = ROUTER_CONFIG['host'].replace('.', '_')
        
        # Lưu running-config
        running_file = f"{BACKUP_DIR}/{hostname}_running_{timestamp}.cfg"
        with open(running_file, 'w') as f:
            f.write(running_config)
        logging.info(f"💾 Đã lưu running-config: {running_file}")
        
        # Lưu startup-config
        startup_file = f"{BACKUP_DIR}/{hostname}_startup_{timestamp}.cfg"
        with open(startup_file, 'w') as f:
            f.write(startup_config)
        logging.info(f"💾 Đã lưu startup-config: {startup_file}")
        
        # Lưu version info
        version_file = f"{BACKUP_DIR}/{hostname}_version_{timestamp}.txt"
        with open(version_file, 'w') as f:
            f.write(version_info)
        logging.info(f"💾 Đã lưu version info: {version_file}")
        
        logging.info("✨ BACKUP HOÀN TẤT THÀNH CÔNG!")
        return True
        
    except Exception as e:
        logging.error(f"❌ LỖI KHI BACKUP: {str(e)}")
        return False

def cleanup_old_backups(days=30):
    """Xóa các backup cũ hơn X ngày"""
    try:
        current_time = time.time()
        deleted_count = 0
        for filename in os.listdir(BACKUP_DIR):
            filepath = os.path.join(BACKUP_DIR, filename)
            if os.path.isfile(filepath):
                file_age = current_time - os.path.getmtime(filepath)
                if file_age > (days * 86400):
                    os.remove(filepath)
                    deleted_count += 1
                    logging.info(f"🗑️  Đã xóa backup cũ: {filename}")
        if deleted_count > 0:
            logging.info(f"🧹 Đã dọn dẹp {deleted_count} backup cũ")
    except Exception as e:
        logging.error(f"❌ Lỗi khi cleanup: {str(e)}")

def scheduled_backup():
    """Chạy backup và cleanup"""
    backup_cisco_config()
    cleanup_old_backups(30)

if __name__ == "__main__":
    logging.info("=" * 60)
    logging.info("🚀 CISCO ROUTER BACKUP SERVICE STARTED")
    logging.info("=" * 60)
    logging.info(f"📍 Router: {ROUTER_CONFIG['host']}:{ROUTER_CONFIG['port']}")
    logging.info(f"⏰ Schedule: {os.getenv('BACKUP_SCHEDULE', '0 2 * * *')}")
    logging.info("=" * 60)
    
    # Đợi router sim khởi động
    logging.info("⏳ Đợi 10 giây để router simulator khởi động...")
    time.sleep(10)
    
    # Chạy backup ngay lập tức khi khởi động
    logging.info("🎯 Chạy backup lần đầu...")
    backup_cisco_config()
    
    # Schedule backup theo lịch
    schedule_time = os.getenv('BACKUP_SCHEDULE', '0 2 * * *')
    hour = schedule_time.split()[1]
    schedule.every().day.at(f"{hour}:00").do(scheduled_backup)
    
    logging.info(f"📅 Đã schedule backup hàng ngày lúc {hour}:00")
    logging.info("✅ Service đang chạy... (Ctrl+C để dừng)")
    
    # Chạy scheduler
    while True:
        schedule.run_pending()
        time.sleep(60)
