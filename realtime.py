import os
import time
from detector import detect

def monitor(path):
    print("\n🔴 REAL-TIME MONITOR STARTED...\n")

    seen = set()

    while True:
        for root, dirs, files in os.walk(path):
            for f in files:
                full = os.path.join(root, f)

                if full not in seen:
                    seen.add(full)

                    status = detect(f)

                    if status != "SAFE":
                        print(f"⚠️ NEW FILE DETECTED: {f} → {status}")

        time.sleep(3)
