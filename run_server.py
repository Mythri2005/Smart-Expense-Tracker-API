import os
import socket
import sys
import uvicorn


def get_available_port(preferred_port: int) -> int:
    for port in range(preferred_port, preferred_port + 20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            try:
                sock.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    raise OSError("No available ports found in the requested range.")


if __name__ == "__main__":
    port_value = sys.argv[1] if len(sys.argv) > 1 else os.getenv("PORT", "8001")
    port = int(port_value)
    actual_port = get_available_port(port)
    print(f"Starting server on port {actual_port}...")
    uvicorn.run("src.main:app", host="127.0.0.1", port=actual_port)
