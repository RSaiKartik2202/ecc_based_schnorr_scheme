import socket
import json
import hashlib
from tinyec import registry
from tinyec.ec import Point

def get_challenge(R_x, pub_x, message, n):
    data = f"{R_x}{pub_x}{message}".encode()
    return int(hashlib.sha256(data).hexdigest(), 16) % n

def run_verifier():
    curve = registry.get_curve('secp192r1')
    print("[Verifier] Listening on port 65432...")
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', 65432))
        s.listen(1)
        conn, addr = s.accept()
        with conn:
            data = conn.recv(4096).decode()
            p = json.loads(data)
            
            # Reconstruct Points using tinyecc Point class
            R = Point(curve, p['r_x'], p['r_y'])
            Q = Point(curve, p['pub_x'], p['pub_y'])
            
            # Verify sG = R + eQ
            e = get_challenge(R.x, Q.x, p['message'], curve.field.n)
            
            left_side = p['s'] * curve.g
            right_side = R + (e * Q)
            
            if left_side == right_side:
                print(f"\n✅ SUCCESS: Message '{p['message']}' is authentic.")
            else:
                print("\n❌ FAILURE: Signature invalid!")

if __name__ == "__main__":
    run_verifier()