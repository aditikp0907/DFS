import socket
import time
import os
from watchdog.observers.polling import PollingObserver as Observer
from watchdog.events import FileSystemEventHandler

BACKUP_HOST = "backup"
BACKUP_PORT = 9000

class Handler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            replicate_to_backup(event.src_path)

def replicate_to_backup(path):
    try:
        with socket.create_connection((BACKUP_HOST, BACKUP_PORT), timeout=2) as s:
            with open(path, "rb") as f:
                data = f.read()
            filename = os.path.basename(path)
            s.sendall(filename.encode() + b"\n" + data)
        print(f"[PRIMARY] Replicated {path}")
    except Exception as e:
        print("[PRIMARY] Replication failed:", e)

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(Handler(), path="/data", recursive=False)
    observer.start()
    print("[PRIMARY] Watching for changes...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
