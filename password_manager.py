import json
import os
from cryptography.fernet import Fernet
import getpass

# password manager class
class PasswordManager:
    def __init__(self):
        self.key_file = "secret.key"
        self.data_file = "passwords.json"
        self.master_password = None
        
        # setup encryption key
        if not os.path.exists(self.key_file):
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
        
        with open(self.key_file, 'rb') as f:
            self.key = f.read()
        self.cipher = Fernet(self.key)
    
    def setup_master_password(self):
        """First time setup or login"""
        if os.path.exists(self.data_file):
            # login
            mp = getpass.getpass("Enter master password: ")
            self.master_password = mp
            try:
                self.load_passwords()
                print("✓ Logged in successfully!\n")
                return True
            except:
                print("✗ Wrong master password!")
                return False
        else:
            # first time setup
            print("=== First Time Setup ===")
            mp = getpass.getpass("Create master password: ")
            mp2 = getpass.getpass("Confirm master password: ")
            if mp == mp2:
                self.master_password = mp
                self.save_passwords({})
                print("✓ Master password created!\n")
                return True
            else:
                print("✗ Passwords don't match!")
                return False
    
    def save_passwords(self, data):
        """Save encrypted passwords to file"""
        json_data = json.dumps(data)
        encrypted = self.cipher.encrypt(json_data.encode())
        with open(self.data_file, 'wb') as f:
            f.write(encrypted)
    
    def load_passwords(self):
        """Load and decrypt passwords"""
        if not os.path.exists(self.data_file):
            return {}
        with open(self.data_file, 'rb') as f:
            encrypted = f.read()
        decrypted = self.cipher.decrypt(encrypted)
        return json.loads(decrypted.decode())
    
    def add_password(self):
        """Add new password entry"""
        site = input("Website/Service name: ")
        username = input("Username/Email: ")
        password = getpass.getpass("Password: ")
        
        data = self.load_passwords()
        data[site] = {
            "username": username,
            "password": password
        }
        self.save_passwords(data)
        print(f"✓ Password for {site} saved!\n")
    
    def get_password(self):
        """Retrieve a password"""
        site = input("Enter website/service name: ")
        data = self.load_passwords()
        
        if site in data:
            print(f"\nWebsite: {site}")
            print(f"Username: {data[site]['username']}")
            print(f"Password: {data[site]['password']}\n")
        else:
            print(f"✗ No password found for {site}\n")
    
    def list_all(self):
        """Show all stored services"""
        data = self.load_passwords()
        if not data:
            print("No passwords stored yet.\n")
            return
        
        print("\n=== Stored Passwords ===")
        for site in data:
            print(f"- {site} ({data[site]['username']})")
        print()
    
    def delete_password(self):
        """Delete a password entry"""
        site = input("Enter website/service to delete: ")
        data = self.load_passwords()
        
        if site in data:
            del data[site]
            self.save_passwords(data)
            print(f"✓ Deleted password for {site}\n")
        else:
            print(f"✗ {site} not found\n")
    
    def search_passwords(self):
        """Search for passwords"""
        query = input("Search: ").lower()
        data = self.load_passwords()
        results = [site for site in data if query in site.lower()]
        
        if results:
            print("\n=== Search Results ===")
            for site in results:
                print(f"- {site} ({data[site]['username']})")
            print()
        else:
            print("No results found.\n")

def main():
    pm = PasswordManager()
    
    print("╔════════════════════════════════╗")
    print("║   Password Manager v1.0        ║")
    print("╚════════════════════════════════╝\n")
    
    if not pm.setup_master_password():
        return
    
    while True:
        print("1. Add password")
        print("2. Get password")
        print("3. List all")
        print("4. Search")
        print("5. Delete password")
        print("6. Exit")
        
        choice = input("\nChoice: ")
        print()
        
        if choice == '1':
            pm.add_password()
        elif choice == '2':
            pm.get_password()
        elif choice == '3':
            pm.list_all()
        elif choice == '4':
            pm.search_passwords()
        elif choice == '5':
            pm.delete_password()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice\n")

if __name__ == "__main__":
    main()
