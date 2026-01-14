# Schnorr Digital Signature Scheme (ECC)

A Python implementation of the Schnorr signature scheme using tinyecc and socket-based communication.

## Prerequisites

- Python 3.8+
- tinyecc library
- python-dotenv library

## Library Installation

Run this command in your VS Code terminal:

```bash
pip install tinyecc python-dotenv
```

## ⚙️ Environment Setup

### 1. Folder Structure

Ensure your project is organized as follows:

- signer/ (contains key_gen.py and signer.py)
- verifier/ (contains verifier.py)

### 2. .env Configuration

Manually create a .env file in both folders with the following content:

```bash
CURVE_NAME=<choosen_curve_name>
PORT_NUMBER=<server_port_number>
```

## 🚀 Execution Instructions

Follow these steps in order to demonstrate the system:

#### Step 1: Generate Identity

1. Open a terminal in the signer folder.

2. Run:

```bash
python3 key_gen.py
```

Note: This populates the PRIVATE_KEY in your signer .env.

#### Step 2: Start Verifier (Server)

1. Open a new terminal in the verifier folder.
2. Run:

```bash
python3 verifier.py
```

#### Step 3: Run Signer (Client)

1. In the signer folder terminal, run:

```bash
python3 signer.py
```

3. Enter your message when prompted.

## 📊 Expected Output

- Signer Terminal: Displays [Signer] Sent signature for message...
- Verifier Terminal:
  - If valid: [Verifier] Signature is valid.
  - If tampered: [Verifier] Signature is invalid.
