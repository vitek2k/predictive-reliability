from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import random
import time
from starlette.responses import Response

app = FastAPI()

REQUEST_COUNT = Counter('app_request_count', 'Total number of requests')
ERROR_COUNT = Counter('app_error_count', 'Total number of errors')
REQUEST_LATENCY = Histogram('app_request_latency_seconds', 'Request latency in seconds')

@app.get("/")
@REQUEST_LATENCY.time()
def root():
    REQUEST_COUNT.inc()

    #random latency spike
    if random.random() < 0.1:
        time.sleep(random.uniform(0.3, 1.0))
    
    #random error
    if random.random() < 0.05:
        ERROR_COUNT.inc()
        return {"status": "error", "message": "Random failure"}
    
    return {"status": "OK"}

@app.get("/metrics")
def metrics():
    data = generate_latest()
    return Response(data, media_type=CONTENT_TYPE_LATEST)