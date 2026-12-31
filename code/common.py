import json, socket
from contextlib import closing

def rpc(host, port, request, timeout=3):
    with closing(socket.create_connection((host, int(port)), timeout=timeout)) as sock:
        sock.sendall((json.dumps(request) + "\n").encode())
        data = b""
        while b"\n" not in data:
            chunk = sock.recv(8192)
            if not chunk:
                raise ConnectionError("connection closed")
            data += chunk
        line = data.split(b"\n", 1)[0]
        return json.loads(line.decode())


