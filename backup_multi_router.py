import os
import yaml
import schedule
import time
from datetime import datetime
from netmiko import ConnectHandler
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

# ================== LOGGING ==================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/app/logs/backup.log'),
        logging.StreamHandler()
    ]
)

# ================== CONSTANTS ==================
BACKUP_DIR = '/app/backups'
ROUTERS_CONFIG_FILE = '/app/routers.yaml'

# ================== LOAD ROUTERS ==================
def load_routers():
    try:
        with open(ROUTERS_CONFIG_FILE, 'r') as f:
            config = yaml.safe_load(f)
        return config.get('routers', [])
    except Exception as e:
        logging.error(f"❌ Lỗi khi đọc routers.yaml: {e}")
        return []

# ================== BACKUP SINGLE ROUTER ==================

def backup_single_router(router):
    router_name = router.get('name', 'Unknown')

    try:
        logging.info(f"🔄 [{router_name}] Bắt đầu backup")

        # 👉 connection_params NẰM Ở ĐÂY
        connection_params = {
            'device_type': router.get('device_type', 'linux'),
            'host': router['host'],
            'port': router.get('port', 23),
            'username': router['username'],
            'password': router['password'],
            'timeout': 30,
            'fast_cli': False,
            'global_delay_factor': 2,
            'session_log': f"/app/logs/{router_name}.log",
        }

        logging.info(f"📡 [{router_name}] Kết nối tới {router['host']}:{connection_params['port']}")
        conn = ConnectHandler(**connection_params)

        # ===== LINUX SIMULATED ROUTER COMMANDS =====
        logging.info(f"📥 [{router_name}] Lấy router config")
        running_config = conn.send_command_timing("cat /etc/router.conf")

        logging.info(f"📥 [{router_name}] Lấy system info")
        system_info = conn.send_command_timing("uname -a")

        conn.disconnect()
        logging.info(f"✅ [{router_name}] Ngắt kết nối")

        # ===== SAVE FILES =====
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        router_dir = os.path.join(BACKUP_DIR, router_name)
        os.makedirs(router_dir, exist_ok=True)

        running_file = os.path.join(router_dir, f"running_{timestamp}.cfg")
        with open(running_file, 'w') as f:
            f.write(running_config)

        system_file = os.path.join(router_dir, f"system_{timestamp}.txt")
        with open(system_file, 'w') as f:
            f.write(system_info)

        logging.info(f"💾 [{router_name}] Backup hoàn tất")
        return {'router': router_name, 'status': 'success'}

    except Exception as e:
        logging.error(f"❌ [{router_name}] LỖI: {e}")
        return {'router': router_name, 'status': 'failed', 'error': str(e)}
# ================== BACKUP ALL ==================
def backup_all_routers():
    routers = load_routers()

    if not routers:
        logging.warning("⚠️ Không có router nào để backup")
        return []

    logging.info("=" * 70)
    logging.info(f"🚀 BẮT ĐẦU BACKUP {len(routers)} ROUTERS")
    logging.info("=" * 70)

    results = []

    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(backup_single_router, r): r['name'] for r in routers}

        for future in as_completed(futures):
            results.append(future.result())

    success = sum(1 for r in results if r['status'] == 'success')
    failed = len(results) - success

    logging.info("=" * 70)
    logging.info(f"📊 KẾT QUẢ: ✅ {success} | ❌ {failed}")
    logging.info("=" * 70)

    return results

# ================== CLEANUP ==================
def cleanup_old_backups(days=30):
    try:
        now = time.time()
        deleted = 0

        for router in os.listdir(BACKUP_DIR):
            router_path = os.path.join(BACKUP_DIR, router)
            if not os.path.isdir(router_path):
                continue

            for file in os.listdir(router_path):
                file_path = os.path.join(router_path, file)
                if os.path.isfile(file_path):
                    age = now - os.path.getmtime(file_path)
                    if age > days * 86400:
                        os.remove(file_path)
                        deleted += 1

        if deleted:
            logging.info(f"🧹 Đã xóa {deleted} file backup cũ")

    except Exception as e:
        logging.error(f"❌ Cleanup lỗi: {e}")

# ================== SCHEDULE ==================
def scheduled_backup():
    backup_all_routers()
    cleanup_old_backups(30)

# ================== MAIN ==================
if __name__ == "__main__":
    logging.info("=" * 70)
    logging.info("🚀 MULTI-ROUTER BACKUP SERVICE STARTED")
    logging.info("=" * 70)

    routers = load_routers()
    for r in routers:
        logging.info(f"• {r['name']} ({r['host']}:{r.get('port',22)})")

    logging.info("⏳ Đợi router khởi động (10s)...")
    time.sleep(10)

    logging.info("🎯 Backup lần đầu")
    backup_all_routers()

    schedule.every().day.at("02:00").do(scheduled_backup)
    logging.info("📅 Đã schedule backup mỗi ngày 02:00")

    while True:
        schedule.run_pending()
        time.sleep(60)
