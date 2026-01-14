import os
import socket
import json
import hashlib
from tinyec import registry
from tinyec.ec import Point
from dotenv import load_dotenv

load_dotenv()

def get_challenge(R_x, pub_x, message, n):
    data = f"{R_x}{pub_x}{message}".encode()
    return int(hashlib.sha256(data).hexdigest(), 16) % n

def run_verifier():
    curve_name = os.getenv("CURVE_NAME")
    curve = registry.get_curve(curve_name)
    port_number = int(os.getenv("PORT_NUMBER"))
    print(f"[Verifier] Listening on port {port_number}...")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', port_number))
        s.listen(1)
        conn, addr = s.accept()
        with conn:
            data = conn.recv(4096).decode()
            p = json.loads(data)

            if p['curve_name'] != curve_name:
                print("[Verifier] Curve name mismatch!")
                return
            
            R = Point(curve, p['r_x'], p['r_y'])
            Q = Point(curve, p['pub_x'], p['pub_y'])
            
            e = get_challenge(R.x, Q.x, p['message'], curve.field.n)
            
            left_side = p['s'] * curve.g
            right_side = R + (e * Q)
            
            if left_side == right_side:
                print("[Verifier] Signature is valid.")
            else:
                print("[Verifier] Signature is invalid.")

if __name__ == "__main__":
    run_verifier()