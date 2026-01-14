import secrets
from tinyec import registry

def generate_persistent_key():
    curve = registry.get_curve('secp192r1')
    priv_key = secrets.randbelow(curve.field.n)
    
    with open(".env_key", "w") as f:
        f.write(f"PRIVATE_KEY={hex(priv_key)}")
    
    pub_key = priv_key * curve.g
    print("--- Identity Created ---")
    print(f"Private Key saved to .env_key")
    print(f"Your Public Key (X): {hex(pub_key.x)}")
    print(f"Your Public Key (Y): {hex(pub_key.y)}")

if __name__ == "__main__":
    print(registry.__file__)
    generate_persistent_key()