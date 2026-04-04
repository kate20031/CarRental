import os
from datetime import datetime

os.makedirs("logs", exist_ok=True)

def log(message):
    with open("logs/app.log", "a", encoding="utf-8") as f:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{time}] {message}\n")