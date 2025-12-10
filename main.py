import time
from random import random

from prometheus_client import start_http_server, Histogram

LATENCY = Histogram(
    "request_latency_seconds",
    "Request latency in seconds"
)

def handle_request():
    with LATENCY.time():
        # time.sleep(random() * 0.3)
        time.sleep(2)

if __name__ == "__main__":
    start_http_server(8000)
    print("Metrics server on http://localhost:8000/metrics")

    while True:
        handle_request()
        time.sleep(0.1)