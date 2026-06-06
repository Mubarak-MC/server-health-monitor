import psutil
import time

THRESHOLD = 80

while True:
    cpu_usage = psutil.cpu_percent(interval=1)

    print(f"CPU Usage: {cpu_usage}%")

    if cpu_usage > THRESHOLD:
        print("ALERT: High CPU Usage")

    time.sleep(5)