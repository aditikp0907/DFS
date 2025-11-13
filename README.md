# Distributed File System (DFS) – Primary–Backup Replication

Practical 8 – Distributed File System (Unit 5)

## 📌 Objective

Implement a **2-node Distributed File System** with **Primary → Backup file replication** using Python, Watchdog, and Docker.

## 🏗️ Architecture

```
Host Machine
│
├── primary container
│     └── /data  (mounted to ./data)
│         └── watches for changes
│         └── sends updated files → backup
│
└── backup container
      └── /data (mounted to ./backup)
          └── receives replicated files
```

## 📂 Project Structure

```
dfs_demo/
│── data/                # Primary folder
│── backup/              # Backup folder
│── dfs_primary.py       # Watches and sends files
│── dfs_backup.py        # Receives and writes files
│── docker-compose.yml   # Defines both containers
│── Dockerfile           # Builds Python image with watchdog
│── README.md            # Documentation
```

## ⚙️ How It Works

### Primary Node

* Watches `/data` for file modifications
* On change → reads updated file
* Sends filename + content to backup via socket

### Backup Node

* Listens on port **9000**
* Receives filename + data
* Writes file into `/data` (mounted to `./backup`)

---

## 🚀 Run the DFS

```sh
docker compose up --build
```

Primary will show:

```
[PRIMARY] Watching for changes...
```

Backup will show:

```
[BACKUP] Listening...
```

---

## 🧪 Test Replication

Run on host:

```sh
echo "hello" > data/file.txt
```

Check if replicated:

```sh
type backup/file.txt
```

Output:

```
hello
```

✔️ **Replication successful**

---

## 🛠️ Technologies Used

* Python
* Watchdog file monitoring
* Socket programming
* Docker / Docker Compose

---

## 📘 Practical Outcome

This practical demonstrates a **simple distributed file system** where any change in the primary node is **automatically replicated** to the backup node.

