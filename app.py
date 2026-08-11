import pymysql
from flask import Flask, jsonify, request

app = Flask(__name__)

# 기본 구조: 별도 config 파일 없이 DB 접속 정보를 애플리케이션에 고정합니다.
DB_HOST = "localhost"
DB_PORT = 33062
DB_NAME = "support"
DB_USER = "support_admin"
DB_PASSWORD = "support_pw_2026"


def connect():
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


def initialize_database():
    with connect() as db, db.cursor() as cursor:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id BIGINT PRIMARY KEY AUTO_INCREMENT,
                title VARCHAR(200) NOT NULL,
                status VARCHAR(30) NOT NULL DEFAULT 'OPEN',
                created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


@app.get("/api/tickets")
def find_all():
    with connect() as db, db.cursor() as cursor:
        cursor.execute("SELECT * FROM tickets ORDER BY id DESC")
        rows = cursor.fetchall()
    return jsonify(rows)


@app.post("/api/tickets")
def create():
    body = request.get_json(silent=True) or {}
    if not body.get("title"):
        return jsonify(message="title이 필요합니다."), 400
    with connect() as db, db.cursor() as cursor:
        cursor.execute(
            "INSERT INTO tickets (title, status) VALUES (%s, %s)",
            (body["title"], body.get("status", "OPEN")),
        )
        ticket_id = cursor.lastrowid
        cursor.execute("SELECT * FROM tickets WHERE id = %s", (ticket_id,))
        row = cursor.fetchone()
    return jsonify(row), 201


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=8083)
