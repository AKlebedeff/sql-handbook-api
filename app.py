
from flask import Flask, jsonify
from datetime import datetime, timezone
import time

app = Flask(__name__)

@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = (
        "https://sql-handbook.de5.net"
    )
    return response


@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>SQL Handbook API</title>
    </head>
    <body>
        <h1>SQL Handbook API</h1>
        <p>Лабораторная работа 3.3</p>
        <p>Исследование динамического контента CDN</p>
        <a href="/api/time">Получить серверное время</a>
    </body>
    </html>
    """


@app.route('/api/time')
def dynamic_time():

    start = time.perf_counter()

    time.sleep(1)

    response = jsonify({
        "current_time": datetime.now(
            timezone.utc
        ).isoformat(),
        "data": "Динамический ответ с задержкой",
        "processing_time_ms": round(
            (time.perf_counter() - start) * 1000, 2
        )
    })

    response.headers["Cache-Control"] = "no-store"

    return response


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
