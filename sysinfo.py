import platform
import os
import socket
import subprocess

def get_android_info():
    try:
        brand = subprocess.getoutput("getprop ro.product.brand")
        model = subprocess.getoutput("getprop ro.product.model")
        version = subprocess.getoutput("getprop ro.build.version.release")
        return brand, model, version
    except:
        return None, None, None

def system_info():
    print("\n💻 SYSTEM INFO (ADVANCED SAFE)\n")

    try:
        if "ANDROID_ROOT" in os.environ:
            brand, model, version = get_android_info()

            print("📱 Device Brand:", brand if brand else "Unknown")
            print("📱 Model:", model if model else "Unknown")
            print("📱 Android Version:", version if version else "Unknown")

        else:
            print("🖥️ OS:", platform.system())
            print("📦 Kernel:", platform.release())

        print("⚙️ Architecture:", platform.machine())

        cpu = platform.processor()
        print("🧠 CPU:", cpu if cpu else "Unknown")

        hostname = socket.gethostname()
        print("🌐 Hostname:", hostname)

        user = os.getenv("USER") or os.getenv("USERNAME")
        print("👤 User:", user if user else "Unknown")

        home = os.path.expanduser("~")
        print("📁 Home Dir:", home)

        print("\n🔒 Safe Mode: No sensitive access")

    except Exception as e:
        print("❌ Error:", e)
