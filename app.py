#!/usr/bin/env python3
import json
import os
import time
from datetime import datetime

SHARED_DIR = "/opt/kana/desktop"
CONFIG_FILE = os.path.join(SHARED_DIR, "config.json")
DATA_FILE = os.path.join(SHARED_DIR, "data.txt")
LOG_FILE = os.path.join(SHARED_DIR, "log.txt")

def read_config():
    """Read configuration from shared volume"""
    try:
        with open(CONFIG_FILE, 'r') as f:
            config = json.load(f)
            return config
    except FileNotFoundError:
        print(f"Config file not found: {CONFIG_FILE}")
        return None

def read_data():
    """Read data from shared volume"""
    try:
        with open(DATA_FILE, 'r') as f:
            data = f.read()
            return data
    except FileNotFoundError:
        print(f"Data file not found: {DATA_FILE}")
        return None

def write_log(message):
    """Append message to log file"""
    try:
        with open(LOG_FILE, 'a') as f:
            timestamp = datetime.now().isoformat()
            f.write(f"[{timestamp}] {message}\n")
    except Exception as e:
        print(f"Error writing to log: {e}")

def main():
    """Main application logic"""
    print("Container-a: Starting application...")
    write_log("Container-a: Application started")
    
    # Read configuration
    config = read_config()
    if config:
        print(f"Config loaded: {config}")
        write_log(f"Config loaded: app={config.get('app_name', 'unknown')}, version={config.get('version')}")
    
    # Read initial data
    data = read_data()
    if data:
        print(f"Data file content:\n{data}")
        write_log("Data file read successfully")
    
    # Keep running
    print("Container-a: Running and monitoring shared directory...")
    write_log("Container-a: Ready and monitoring")
    
    try:
        while True:
            time.sleep(30)
            write_log("Container-a: Heartbeat")
    except KeyboardInterrupt:
        print("Container-a: Shutting down...")
        write_log("Container-a: Shutting down")

if __name__ == "__main__":
    main()