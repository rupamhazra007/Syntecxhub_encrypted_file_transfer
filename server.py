import socket
import os
from crypto_utils import decrypt_data, verify_hmac

HOST = '127.0.0.1'
PORT = 5000

os.makedirs("storage", exist_ok=True)

server = socket.socket()
server.bind((HOST, PORT))
server.listen(1)

print("Server listening...")

conn, addr = server.accept()
print(f"Connected from {addr}")

data = b''

# Receive all data
while True:
    chunk = conn.recv(4096)
    if not chunk:
        break
    data += chunk

try:
    # Split into 3 parts: filename | hmac | encrypted_data
    filename, received_hmac, encrypted_data = data.split(b'|', 2)

    filename = filename.decode()
    received_hmac = received_hmac.decode()

    # Verify HMAC
    if verify_hmac(encrypted_data, received_hmac):
        decrypted = decrypt_data(encrypted_data)

        with open(f"storage/{filename}", "wb") as f:
            f.write(decrypted)

        print("File received and saved successfully ✅")
    else:
        print("HMAC verification failed ❌")

except Exception as e:
    print("Error processing file:", e)

conn.close()