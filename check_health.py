import sys
import time
import urllib.request

for attempt in range(1, 11):
    try:
        reply = urllib.request.urlopen("http://127.0.0.1:5000/health", timeout=5)
        print("Health check passed:", reply.read().decode())
        sys.exit(0)
    except OSError as error:
        print(f"Try {attempt}: application is not ready ({error})")
        time.sleep(1)

print("Health check failed")
sys.exit(1)
