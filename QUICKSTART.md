# Quick Start Guide

## Installation

1. **Install Python 3.10+** (if not already installed)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   Or:
   ```bash
   pip3 install -r requirements.txt
   ```

## Basic Usage

### 1. Encrypt Files (with backup - recommended)

```bash
python simulator.py --encrypt --backup
```

This will:
- Create a backup of all files
- Encrypt all files in `test_files/`
- Generate and save an encryption key
- Create a ransom note

### 2. Decrypt Files

```bash
python simulator.py --decrypt
```

This will:
- Load the encryption key
- Decrypt all `.locked` files
- Restore original filenames

### 3. Restore from Backup

If something goes wrong, restore from backup:

```bash
python simulator.py --restore
```

### 4. View Logs

```bash
python simulator.py --logs
```

## Testing the Simulator

1. **Add test files** to `test_files/` directory (sample files are already included)

2. **Encrypt:**
   ```bash
   python simulator.py --encrypt --backup
   ```

3. **Verify encryption:** Check that files now have `.locked` extension

4. **Decrypt:**
   ```bash
   python simulator.py --decrypt
   ```

5. **Verify decryption:** Check that original files are restored

## Important Safety Notes

- ✅ Only operates on `test_files/` directory
- ✅ All encryption is reversible
- ✅ Keys are saved locally
- ✅ Backups are created (if `--backup` flag is used)
- ⚠️ Never use on production systems
- ⚠️ Never use on real data

## Troubleshooting

**ModuleNotFoundError: No module named 'cryptography'**
- Solution: Run `pip install cryptography` or `pip3 install cryptography`

**Key file not found**
- Solution: Make sure you've run `--encrypt` first to generate a key

**No files to encrypt/decrypt**
- Solution: Add files to the `test_files/` directory

