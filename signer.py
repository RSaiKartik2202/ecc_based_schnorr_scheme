import socket
import json
import random
import hashlib
from tinyec import registry
from tinyec.ec import Point

def get_challenge(R_x, pub_x, message, n):
    data = f"{R_x}{pub_x}{message}".encode()
    return int(hashlib.sha256(data).hexdigest(), 16) % n

def run_signer():
    curve = registry.get_curve('secp192r1')

    try:
        with open(".env_key", "r") as f:
            priv_hex = f.read().split('=')[1]
            priv_key = int(priv_hex, 16)
    except FileNotFoundError:
        print("Error: Run key_gen.py first!")
        return
    
    message = input("Enter message to sign: ")
    pub_key = priv_key * curve.g
    
    k = random.randint(1, curve.field.n - 1)
    R = k * curve.g
    
    e = get_challenge(R.x, pub_key.x, message, curve.field.n)
    s = (k + e * priv_key) % curve.field.n
    
    payload = {
        "message": message,
        "r_x": R.x, "r_y": R.y,
        "s": s,
        "pub_x": pub_key.x, "pub_y": pub_key.y
    }
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(('127.0.0.1', 65432))
        sock.sendall(json.dumps(payload).encode())
        print(f"[Signer] Sent signature for message: {message}")

if __name__ == "__main__":
    run_signer()