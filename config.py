import os
from dotenv import load_dotenv

# Cherche le .env dans plusieurs emplacements possibles (local + Docker)
for env_path in [
    "/opt/airflow/.env",
    os.path.join(os.path.dirname(__file__), ".env"),
    os.path.join(os.path.dirname(__file__), "../.env"),
]:
    if os.path.exists(env_path):
        load_dotenv(env_path, override=True)  # ✅ override=True force l'écrasement
        print(f"[CONFIG] .env chargé depuis : {env_path}")
        break
else:
    print("[CONFIG] ⚠️ Aucun fichier .env trouvé — valeurs hardcodées utilisées")

# =========================
# MINIO (Data Lake)
# =========================
MINIO_ENDPOINT   = os.getenv("MINIO_ENDPOINT",   "minio:9000")      # ✅
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY",  "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY",  "minioadmin")

MINIO_BUCKET_BRONZE = os.getenv("MINIO_BUCKET_BRONZE", "bronze")
MINIO_BUCKET_SILVER = os.getenv("MINIO_BUCKET_SILVER", "silver")
MINIO_BUCKET_GOLD   = os.getenv("MINIO_BUCKET_GOLD",   "gold")

# =========================
# KAFKA (Ingestion)
# =========================
KAFKA_BROKER = os.getenv("KAFKA_BROKER", "kafka:9092")              # ✅
KAFKA_TOPIC  = os.getenv("KAFKA_TOPIC",  "news-raw")

# =========================
# POSTGRESQL (Warehouse)
# =========================
POSTGRES_HOST     = os.getenv("POSTGRES_HOST",     "postgres")      # ✅
POSTGRES_PORT     = os.getenv("POSTGRES_PORT",     "5432")
POSTGRES_DB       = os.getenv("POSTGRES_DB",       "news_dw")
POSTGRES_USER     = os.getenv("POSTGRES_USER",     "admin")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin")

POSTGRES_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# =========================
# AIRFLOW
# =========================
AIRFLOW_HOME = os.getenv("AIRFLOW_HOME", "/opt/airflow")

# =========================
# DEBUG
# =========================
if os.getenv("CONFIG_DEBUG", "false").lower() == "true":
    print("=== CONFIG LOADED ===")
    print(f"  MINIO_ENDPOINT   : {MINIO_ENDPOINT}")
    print(f"  KAFKA_BROKER     : {KAFKA_BROKER}")
    print(f"  POSTGRES_HOST    : {POSTGRES_HOST}")
    print(f"  POSTGRES_DB      : {POSTGRES_DB}")
    print("=====================")