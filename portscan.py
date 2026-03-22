import socket

def scan_ports(target):
    ports = [21,22,80,443,8080]

    for p in ports:
        s = socket.socket()
        s.settimeout(0.5)

        if s.connect_ex((target, p)) == 0:
            print(f"🟢 Port {p} OPEN")
        else:
            print(f"🔴 Port {p} CLOSED")

        s.close()
