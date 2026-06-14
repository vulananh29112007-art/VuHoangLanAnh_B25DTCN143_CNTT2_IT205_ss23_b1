import os

def create_log_dir():
    os.makedirs("logs", exist_ok=True)