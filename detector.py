import os

def detect(filename):
    filename = filename.lower()
    score = 0

    # Extensions
    if any(filename.endswith(x) for x in [".exe",".bat",".sh",".js",".apk"]):
        score += 3

    # Keywords
    if any(k in filename for k in ["hack","crack","virus","malware","spy","keylog"]):
        score += 2

    # Hidden
    if filename.startswith("."):
        score += 1

    # Double extension
    if filename.count(".") > 2:
        score += 2

    # Long random names
    if len(filename) > 25:
        score += 1

    # ===== DECISION =====
    if score >= 5:
        return "MALICIOUS"
    elif score >= 2:
        return "SUSPICIOUS"
    return "SAFE"
