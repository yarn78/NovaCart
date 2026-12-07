import os
import psycopg2
import redis
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host=os.getenv("REDIS_HOST", "cache"), decode_responses=True)


def db_password():
    path = os.getenv("DB_PASSWORD_FILE")
    if path:
        with open(path) as f:
            return f.read().strip()
    return os.getenv("DB_PASSWORD")


def db_connect():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=db_password(),
    )


@app.route("/")
def home():
    return "Bienvenue sur NovaCart"


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/visits")
def visits():
    conn = db_connect()
    with conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY)")
        cur.execute("INSERT INTO visits DEFAULT VALUES")
        cur.execute("SELECT COUNT(*) FROM visits")
        total = cur.fetchone()[0]
    conn.close()
    return {"base_de_donnees": total, "cache": cache.incr("visits")}