import os
from flask import Flask, jsonify
import psycopg2
import redis

app = Flask(__name__)

DB_HOST = os.getenv("POSTGRES_HOST", "db")
DB_NAME = os.getenv("POSTGRES_DB", "devopsdb")
DB_USER = os.getenv("POSTGRES_USER", "devops")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "devopspass")
REDIS_HOST = os.getenv("REDIS_HOST", "cache")

r = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)


def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS
    )


@app.route("/")
def index():
    visitas = r.incr("visitas")
    return jsonify(
        {
            "servicio": "api-devops-nivel-1",
            "visitas_redis": visitas,
            "estado": "ok",
        }
    )


@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1;")
        cur.close()
        conn.close()
        r.ping()
        return jsonify({"postgres": "ok", "redis": "ok"}), 200
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
