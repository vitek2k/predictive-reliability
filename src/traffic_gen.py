import requests
import random
import time

URL = "http://localhost:8000/"

#baseline RPS
BASE_DELAY = 0.2 # 5 req/s

while True:
    try:
        #random traffic spike
        delay = BASE_DELAY
        if random.random() < 0.1:
            delay = random.uniform(0.01, 0.05) # heavy load burst

        requests.get(URL)
        time.sleep(delay)

    except Exception as e:
        print("Request failed:", e)
        time.sleep(1)