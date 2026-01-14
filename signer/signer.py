import os
import socket
import json
import secrets
import hashlib
from tinyec import registry
from tinyec.ec import Point
from dotenv import load_dotenv

load_dotenv()

def get_challenge(R_x, pub_x, message, n):
    data = f"{R_x}{pub_x}{message}".encode()
    return int(hashlib.sha256(data).hexdigest(), 16) % n

def run_signer():
    curve_name = os.getenv("CURVE_NAME")
    curve = registry.get_curve(curve_name)

    priv_key = int(os.getenv("PRIVATE_KEY"), 16)
    
    message = input("Enter message to sign: ")
    pub_key = priv_key * curve.g
    
    k = secrets.randbelow(curve.field.n - 1) + 1
    R = k * curve.g
    
    e = get_challenge(R.x, pub_key.x, message, curve.field.n)
    s = (k + e * priv_key) % curve.field.n
    
    payload = {
        "message": message,
        "r_x": R.x, "r_y": R.y,
        "s": s,
        "pub_x": pub_key.x, "pub_y": pub_key.y,
        "curve_name": curve_name
    }
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        port_number = int(os.getenv("PORT_NUMBER"))
        sock.connect(('127.0.0.1', port_number))
        sock.sendall(json.dumps(payload).encode())
        print(f"[Signer] Sent signature for message: {message}")

if __name__ == "__main__":
    run_signer()