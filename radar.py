import sys
import time

# Elite hacker-style smooth spinner
frames = [
    "⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"
]

i = 0

def radar_scan():
    global i
    frame = frames[i % len(frames)]
    
    sys.stdout.write(f"\r🟢 Scan Engine Active {frame}")
    sys.stdout.flush()
    
    i += 1
    time.sleep(0.01)
