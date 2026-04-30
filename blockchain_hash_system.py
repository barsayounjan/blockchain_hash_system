import hashlib
import json

# Function to generate hash
def hash_data(data):
 return hashlib.sha256(data.encode()).hexdigest()

# Load blockchain from file
try:
 with open("blockchain.txt", "r") as file:
 blockchain = json.load(file)
except:
 blockchain = []

# Stored password hash
stored_hash = None

# Function to create a block
def create_block(data, prev_hash):
 block_content = data + prev_hash
 block_hash = hash_data(block_content)
 return {
 "data": data,
 "prev_hash": prev_hash,
 "hash": block_hash
 }

print("=== Secure Blockchain-Based Hash System ===")

while True:
 print("\n1. Register Password")
 print("2. Login")
 print("3. Add Data to Blockchain")
 print("4. View Blockchain")
 print("5. Exit")

 choice = input("Enter choice: ")

 # Register
 if choice == "1":
 password = input("Enter password: ")
 stored_hash = hash_data(password)
 print("Password securely stored (hashed) ")

 # Login
 elif choice == "2":
 if stored_hash is None:
 print("No password registered!")
 else:
 password = input("Enter password: ")
 if hash_data(password) == stored_hash:
 print("Access Granted ")
 else:
 print("Access Denied ")

 # Add block
 elif choice == "3":
 data = input("Enter data for block: ")
 prev_hash = blockchain[-1]["hash"] if blockchain else "0"
 block = create_block(data, prev_hash)
 blockchain.append(block)

 # SAVE to file
 with open("blockchain.txt", "w") as file:
 json.dump(blockchain, file)

 print("Block added and saved ")

 # View blockchain
 elif choice == "4":
 if not blockchain:
 print("Blockchain is empty!")
 else:
 for i, block in enumerate(blockchain):
 print(f"\n--- Block {i+1} ---")
 print("Data:", block["data"])
 print("Previous Hash:", block["prev_hash"])
 print("Hash:", block["hash"])

 # Exit
 elif choice == "5":
 print("Exiting...")
 break

 else:
 print("Invalid choice!")