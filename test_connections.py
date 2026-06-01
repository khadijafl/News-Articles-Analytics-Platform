from minio import Minio
from kafka import KafkaProducer
import psycopg2
from config import *

print("\n══════════════════════════════════")
print("   TEST DES CONNEXIONS")
print("══════════════════════════════════\n")

# ── Test MinIO ──────────────────────────────
try:
    client = Minio(MINIO_ENDPOINT, access_key=MINIO_ACCESS_KEY,
                   secret_key=MINIO_SECRET_KEY, secure=False)
    buckets = [b.name for b in client.list_buckets()]
    print(f"✅ MinIO connecté  — Buckets : {buckets}")
except Exception as e:
    print(f"❌ MinIO échoué    — {e}")

# ── Test Kafka ──────────────────────────────
try:
    producer = KafkaProducer(bootstrap_servers=KAFKA_BROKER)
    producer.close()
    print(f"✅ Kafka connecté  — Broker : {KAFKA_BROKER}")
except Exception as e:
    print(f"❌ Kafka échoué    — {e}")

# ── Test PostgreSQL ─────────────────────────
try:
    conn = psycopg2.connect(
        host=POSTGRES_HOST, port=POSTGRES_PORT,
        dbname=POSTGRES_DB, user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )
    conn.close()
    print(f"✅ PostgreSQL connecté — DB : {POSTGRES_DB}")
except Exception as e:
    print(f"❌ PostgreSQL échoué   — {e}")

print("\n══════════════════════════════════\n")