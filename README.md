# Password Manager

A simple local password manager built with Python that encrypts your passwords using AES encryption.

## Features
- Stores passwords encrypted on disk
- Master password protection
- Add, retrieve, delete, and search passwords
- Secure key handling with Fernet encryption
- Local storage (passwords.json)

## Requirements
```bash
pip install cryptography
```

## How to Use

1. Install dependencies:
```bash
pip install cryptography
```

2. Run the program:
```bash
python password_manager.py
```

3. First time? Create a master password
4. Use the menu to manage your passwords

## Menu Options
1. **Add password** - Store new credentials
2. **Get password** - Retrieve saved passwords
3. **List all** - See all stored services
4. **Search** - Find passwords by name
5. **Delete password** - Remove entries
6. **Exit** - Close the program

## Security Features
- AES encryption using Fernet (symmetric encryption)
- Master password required for access
- Encrypted JSON storage
- Secure key file (secret.key)

## Files Generated
- `secret.key` - Encryption key (don't share this!)
- `passwords.json` - Encrypted password storage

## Important Notes
⚠️ Keep your master password safe - you can't recover it if forgotten
⚠️ Don't delete secret.key or you'll lose access to your passwords
⚠️ This is for local use only - not meant for production

## Example Links
Check out similar projects:
- [Link 1](https://github.com/topics/password-manager)
- [Link 2](https://realpython.com/python-password-manager/)

---
Made for CyberSecurity Week 1 Task
