import os

# توكن بوت الضحية
VICTIM_BOT_TOKEN = os.getenv("VICTIM_BOT_TOKEN", "8897664194:AAGONMSeo0Wpl-U3i5GM_EeOuKxLPKBlo0A")

# توكن بوت المتحكم
ADMIN_BOT_TOKEN = os.getenv("ADMIN_BOT_TOKEN", "9114312124:AAGgc_8o3_j9YpxUP9CNTLVLY1-qN_wvkeU")

# آيدي حسابك
ADMIN_ID = int(os.getenv("ADMIN_ID", "8491862583"))

# بيانات my.telegram.org
API_ID = int(os.getenv("API_ID", "39166238"))
API_HASH = os.getenv("API_HASH", "a4bebea9ba68d31b59223eb5638aec62")

SESSIONS_DIR = os.getenv("SESSIONS_DIR", "sessions")
