import os
import secrets
from dotenv import load_dotenv, set_key
from tinyec import registry

load_dotenv()

def generate_persistent_key():
    curve_name = os.getenv("CURVE_NAME")
    if not curve_name:
        print("Error: Please set CURVE_NAME in .env first!")
        return
    curve = registry.get_curve(curve_name)
    priv_key = secrets.randbelow(curve.field.n-1) + 1
    set_key(".env", "PRIVATE_KEY", hex(priv_key))
    
    pub_key = priv_key * curve.g
    print(f"--- Identity Generated (Curve: {curve_name}) ---")
    print(f"Private Key secured in signer/.env")
    print(f"Public Key (X): {hex(pub_key.x)}")
    print(f"Public Key (Y): {hex(pub_key.y)}")

if __name__ == "__main__":
    generate_persistent_key()