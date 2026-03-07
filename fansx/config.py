import os
from dotenv import load_dotenv

load_dotenv(".env")

MAX_BOT = int(os.getenv("MAX_BOT", "1000"))

DEVS = list(map(int, os.getenv("DEVS", "7716690774").split()))

API_ID = int(os.getenv("API_ID", "29746676"))

API_HASH = os.getenv("API_HASH", "4aa3fbafe13d9960dabfd1b8acc7f071")

BOT_TOKEN = os.getenv("BOT_TOKEN", "8392862797:AAHRt9XQtptaq6GMshXZ9KE7njX-czhvw5g")

OWNER_ID = int(os.getenv("OWNER_ID", "8575701269"))

BLACKLIST_CHAT = list(map(int, os.getenv("BLACKLIST_CHAT", "-1003192483568").split()))

RMBG_API = os.getenv("RMBG_API", "Y8mKMpDEsaZsvRikj4xk8xRR")

MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://ahmadxtr12_db_user:v53WHlriSEYiVGba@cluster0.qmovdug.mongodb.net/?appName=Cluster0")
LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "-1003455004437"))
