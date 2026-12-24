from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import socket
import os
import time
import math

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route("/", methods=["GET"])
def index():
    return (
        jsonify(
            {
                "status": "alive for sure",
                "hostname": socket.gethostname(),
                "engine": "pure-python",
            }
        ),
        200,
    )


@app.route("/heavy", methods=["GET"])
def heavy():
    start_time = time.time()

    for i in range(1, 25000):
        _ = math.factorial(i % 500)

    duration = time.time() - start_time
    return jsonify({"status": "completed", "duration_seconds": round(duration, 3)}), 200


@app.route("/crash", methods=["POST"])
def crash():
    print("Команда /crash! Завершение работы...", flush=True)
    os._exit(1)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
