import json
import socket
import threading
import time

HOST = "0.0.0.0"
PORT = 5000
TTL_SECONDS = 15

nodes = {}
lock = threading.Lock()


def send_json(conn, data):
    conn.sendall((json.dumps(data) + "\n").encode())


def cleanup_loop():
    while True:
        time.sleep(5)
        now = time.time()
        with lock:
            expired = [
                node_id for node_id, info in nodes.items()
                if now - info["last_seen"] > TTL_SECONDS
            ]
            for node_id in expired:
                del nodes[node_id]


def handle_client(conn, addr):
    try:
        buffer = b""
        while True:
            chunk = conn.recv(4096)
            if not chunk:
                break
            buffer += chunk
            while b"\n" in buffer:
                raw, buffer = buffer.split(b"\n", 1)
                if not raw.strip():
                    continue

                req = json.loads(raw.decode())
                cmd = req.get("cmd")

                if cmd in ("REGISTER", "HEARTBEAT"):
                    required = ("node_id", "name", "host", "port")
                    if not all(k in req for k in required):
                        send_json(conn, {"ok": False, "error": "missing fields"})
                        continue

                    info = {
                        "node_id": int(req["node_id"]),
                        "name": req["name"],
                        "host": req["host"],
                        "port": int(req["port"]),
                        "last_seen": time.time(),
                    }

                    with lock:
                        nodes[str(info["node_id"])] = info

                    send_json(conn, {"ok": True, "node": info})

                elif cmd == "RESOLVE":
                    name = req.get("name")
                    with lock:
                        found = None
                        for info in nodes.values():
                            if info["name"] == name:
                                found = dict(info)
                                break

                    if found:
                        send_json(conn, {"ok": True, "node": found})
                    else:
                        send_json(conn, {"ok": False, "error": "name not found"})

                elif cmd == "MEMBERS":
                    with lock:
                        members = [dict(x) for x in nodes.values()]
                    send_json(conn, {"ok": True, "nodes": members})

                elif cmd == "REMOVE":
                    node_id = str(req.get("node_id"))
                    with lock:
                        nodes.pop(node_id, None)
                    send_json(conn, {"ok": True})

                elif cmd == "PING":
                    send_json(conn, {"ok": True, "time": time.time()})

                else:
                    send_json(conn, {"ok": False, "error": "unknown command"})
    except (ConnectionError, json.JSONDecodeError):
        pass
    finally:
        conn.close()


def main():
    threading.Thread(target=cleanup_loop, daemon=True).start()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[REGISTRY] listening on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    main()
