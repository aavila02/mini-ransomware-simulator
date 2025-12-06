# Mini Ransomware Simulator (Educational Only)

⚠️ **WARNING: This tool is for educational purposes only!**

This project simulates ransomware behavior in a safe, controlled environment for learning about cybersecurity, incident response, and encryption/decryption processes.

## Features

- ✅ **Safe Encryption**: Only operates on files in the designated `test_files/` directory
- ✅ **Reversible**: All encryption can be reversed with the provided key
- ✅ **Educational**: Learn how ransomware works without risk
- ✅ **Logging**: Comprehensive activity logging for analysis
- ✅ **Safety Controls**: Multiple safeguards prevent accidental damage

## Requirements

- Python 3.10 or higher
- `cryptography` library

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Project Structure

```
mini_ransomware_simulator/
├── simulator.py          # Main entry point
├── encrypter.py          # Encryption logic
├── decrypter.py          # Decryption logic
├── utils.py              # Shared utilities
├── logs/                 # Activity logs
├── keys/                 # Encryption keys (generated)
└── test_files/           # Safe test files directory
```

## Usage

### Encrypt Files

Encrypt all files in the `test_files/` directory:

```bash
python simulator.py --encrypt
```

This will:
- Generate an encryption key
- Encrypt all files in `test_files/`
- Save encrypted files with `.locked` extension
- Create a ransom note with recovery instructions
- Save the key to `keys/key.json`

### Decrypt Files

Decrypt all encrypted files:

```bash
python simulator.py --decrypt
```

Or specify a key file:

```bash
python simulator.py --decrypt --key keys/key.json
```

This will:
- Load the encryption key
- Decrypt all `.locked` files
- Restore original filenames
- Remove the ransom note

### View Logs

View recent activity logs:

```bash
python simulator.py --logs
```

## Safety Features

1. **Path Validation**: Only operates within the project directory
2. **Directory Restriction**: Only encrypts files in `test_files/`
3. **Warning Banner**: Displays warning on startup
4. **Reversible Encryption**: All operations can be undone
5. **Key Preservation**: Encryption key is saved locally

## How It Works

### Encryption Process

1. Scans `test_files/` directory recursively
2. Generates an AES-256 encryption key (Fernet)
3. Encrypts each file using the key
4. Saves encrypted version as `filename.ext.locked`
5. Removes original file
6. Creates ransom note with recovery instructions

### Decryption Process

1. Loads encryption key from `keys/key.json`
2. Scans for all `.locked` files
3. Decrypts each file using the key
4. Restores original filename
5. Removes encrypted version
6. Deletes ransom note

## Educational Use Cases

- Understanding ransomware behavior
- Learning about encryption/decryption
- Incident response training
- Cybersecurity education
- Testing backup and recovery procedures

## Important Notes

- ⚠️ **Never use on production systems**
- ⚠️ **Never use on real data**
- ⚠️ **Keep your encryption keys safe**
- ⚠️ **This is a simulation tool only**

## License

This project is for educational purposes only. Use responsibly.

## Disclaimer

This tool is provided as-is for educational purposes. The authors are not responsible for any misuse or damage caused by this software. Always use in a controlled, isolated environment.

