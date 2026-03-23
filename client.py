import socket
from crypto_utils import encrypt_data, generate_hmac

HOST = '127.0.0.1'
PORT = 5000

client = socket.socket()
client.connect((HOST, PORT))

filename = input("Enter file name: ")

# Read file
with open(filename, "rb") as f:
    data = f.read()

# Encrypt
encrypted_data = encrypt_data(data)

# Generate HMAC
file_hmac = generate_hmac(encrypted_data)

# Send structured data
# format: filename|hmac|data
client.send((filename + "|").encode())
client.send((file_hmac + "|").encode())
client.sendall(encrypted_data)

print("File sent successfully 🚀")

client.close()