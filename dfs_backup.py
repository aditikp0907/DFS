import socket
import os

HOST = "0.0.0.0"
PORT = 9000

print("[BACKUP] Waiting for replication...")

with socket.socket() as server:
    server.bind((HOST, PORT))
    server.listen()

    while True:
        conn, _ = server.accept()
        with conn:
            data = conn.recv(4096)

            if not data:
                continue

            filename, filedata = data.split(b"\n", 1)

            filepath = os.path.join("/data", filename.decode())
            with open(filepath, "wb") as f:
                f.write(filedata)

            print(f"[BACKUP] Updated file: {filepath}")
