"""NRB VPS Bot configuration. Secrets are loaded from environment variables."""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()

def _csv_ids(value):
    return [int(item.strip()) for item in value.split(",") if item.strip().isdigit()]

ADMIN_IDS = _csv_ids(os.getenv("ADMIN_IDS", ""))

VPS_RESOURCES = {
    "ram_gb": int(os.getenv("VPS_RAM_GB", "2")),
    "cpu": int(os.getenv("VPS_CPU", "2")),
    "disk_gb": int(os.getenv("VPS_DISK_GB", "20")),
}
