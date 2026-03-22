import os
import platform
import shutil
import time

from detector import detect
from radar import radar_scan
from report import save_report
from online_check import check_file_hash
from netintel import ip_lookup
from portscan import scan_ports
from sysinfo import system_info

# ===== BANNER =====
def banner():
    print("\033[1;32m")
    print("██████╗ ██╗   ██╗██████╗ ███████╗██████╗ ███████╗")
    print("██╔══██╗╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔════╝")
    print("██████╔╝ ╚████╔╝ ██████╔╝█████╗  ██████╔╝█████╗  ")
    print("██╔═══╝   ╚██╔╝  ██╔══██╗██╔══╝  ██╔═══╝ ██╔══╝  ")
    print("██║        ██║   ██║  ██║███████╗██║     ███████╗")
    print("╚═╝        ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝")
    print("\033[1;33mCreated by Bitan 🚀\033[0m\n")

# ===== PROGRESS =====
def progress_bar(current, total):
    percent = int((current / total) * 100) if total else 0
    bar = "█" * (percent // 2) + "-" * (50 - percent // 2)
    return f"[{bar}] {percent}%"

# ===== QUARANTINE =====
Q_DIR = "quarantine"
os.makedirs(Q_DIR, exist_ok=True)

def quarantine(files):
    for f in files:
        try:
            name = os.path.basename(f)
            shutil.move(f, os.path.join(Q_DIR, name))
            print(f"🔐 Quarantined: {name}")
        except:
            print(f"❌ Failed: {f}")

# ===== START =====
banner()

print("1. 🔍 File Scanner")
print("2. 🌐 IP Intelligence")
print("3. 🔎 Port Scanner")
print("4. 💻 System Info")

choice = input("\nSelect option: ")

# ===== OPTION 2 =====
if choice == "2":
    ip = input("Enter IP: ")
    data = ip_lookup(ip)

    print("\n🌐 IP INFO\n")
    for k, v in data.items():
        print(f"{k}: {v}")
    exit()

# ===== OPTION 3 =====
elif choice == "3":
    target = input("Enter target IP: ")
    scan_ports(target)
    exit()

# ===== OPTION 4 =====
elif choice == "4":
    system_info()
    exit()

# ===== FILE SCANNER =====
print("\n🔍 Scanning Started...\n")

path = input("Enter path (Enter for default): ")
if not path:
    path = "/sdcard" if "ANDROID_ROOT" in os.environ else "/"

total = sum(len(files) for _, _, files in os.walk(path))

count = 0
risk = 0
danger = []
results = []

start_time = time.time()

for root, dirs, files in os.walk(path):
    for file in files:
        count += 1

        print(f"\r{progress_bar(count, total)} ", end="")
        radar_scan()

        full = os.path.join(root, file)
        status = detect(file)

        online = check_file_hash(full)

        print()

        if status == "MALICIOUS":
            print(f"\033[1;31m🚨 {file} → MALICIOUS\033[0m")
            print(f"🌐 {online}")
            risk += 3
            danger.append(full)

        elif status == "SUSPICIOUS":
            print(f"\033[1;33m⚠️ {file} → SUSPICIOUS\033[0m")
            print(f"🌐 {online}")
            risk += 1

        else:
            print(f"\033[1;32m✅ {file} → SAFE\033[0m")

        results.append({"file": file, "status": status})

# SAVE REPORT
save_report(results)

end_time = time.time()

# FINAL RESULT
print("\n===== FINAL RESULT =====")

if risk >= 10:
    print("🚨 HIGH RISK SYSTEM")
elif risk >= 5:
    print("⚠️ MEDIUM RISK")
else:
    print("✅ SAFE SYSTEM")

print("\n===== DANGEROUS FILES =====")
for d in danger:
    print("🚨", d)

if danger:
    ch = input("\nMove to quarantine? (y/n): ")
    if ch.lower() == "y":
        quarantine(danger)

print("\n===== STATS =====")
print("Files Scanned:", count)
print("Threats:", len(danger))
print("Time:", round(end_time - start_time, 2), "sec")

print("\n💀 CYBEREYE X COMPLETE")
