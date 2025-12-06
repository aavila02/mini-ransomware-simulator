"""
Decryption module for the Mini Ransomware Simulator.
Handles key loading, file decryption, and restoration.
"""

import json
import logging
import os
from pathlib import Path
from cryptography.fernet import Fernet
from typing import Optional

logger = logging.getLogger(__name__)


class Decrypter:
    """Handles decryption operations."""
    
    def __init__(self, test_files_dir: Path, keys_dir: Path):
        """
        Initialize the decrypter.
        
        Args:
            test_files_dir: Directory containing encrypted files
            keys_dir: Directory where encryption keys are stored
        """
        self.test_files_dir = test_files_dir
        self.keys_dir = keys_dir
        self.key = None
        self.cipher = None
    
    def load_key(self, key_file: Optional[Path] = None) -> bool:
        """
        Load the encryption key from a JSON file.
        
        Args:
            key_file: Path to key file. If None, looks in keys_dir/key.json
            
        Returns:
            True if key loaded successfully, False otherwise
        """
        if key_file is None:
            key_file = self.keys_dir / "key.json"
        
        try:
            if not key_file.exists():
                logger.error(f"Key file not found: {key_file}")
                return False
            
            with open(key_file, 'r') as f:
                key_data = json.load(f)
            
            # Extract key
            key_string = key_data.get('key')
            if not key_string:
                logger.error("Invalid key file format: 'key' field missing")
                return False
            
            self.key = key_string.encode('utf-8')
            self.cipher = Fernet(self.key)
            
            logger.info(f"Key loaded from {key_file}")
            return True
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse key file: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"Failed to load key: {str(e)}")
            return False
    
    def find_encrypted_files(self) -> list:
        """
        Find all files with .locked extension in the test directory.
        
        Returns:
            List of encrypted file paths
        """
        encrypted_files = []
        
        if not self.test_files_dir.exists():
            return encrypted_files
        
        for root, dirs, filenames in os.walk(self.test_files_dir):
            for filename in filenames:
                if filename.endswith('.locked'):
                    file_path = Path(root) / filename
                    encrypted_files.append(file_path)
        
        return encrypted_files
    
    def decrypt_file(self, encrypted_path: Path) -> bool:
        """
        Decrypt a single file.
        
        Args:
            encrypted_path: Path to the encrypted file (.locked)
            
        Returns:
            True if decryption succeeded, False otherwise
        """
        try:
            # Read encrypted file
            with open(encrypted_path, 'rb') as f:
                encrypted_data = f.read()
            
            # Decrypt the data
            try:
                decrypted_data = self.cipher.decrypt(encrypted_data)
            except Exception as e:
                logger.error(f"Decryption failed for {encrypted_path}: {str(e)}")
                logger.error("This may indicate an incorrect key or corrupted file.")
                return False
            
            # Restore original filename (remove .locked extension)
            # If file is "file.txt.locked", we want "file.txt"
            # Path.stem removes the last extension, so "file.txt.locked" -> stem is "file.txt"
            # Then we need to add back the original extension
            if encrypted_path.name.endswith('.locked'):
                # Get the name without .locked
                name_without_locked = encrypted_path.stem  # This gives us "file.txt" from "file.txt.locked"
                original_path = encrypted_path.parent / name_without_locked
            else:
                # Fallback: just remove .locked if it's in the name
                original_path = encrypted_path.with_name(
                    encrypted_path.name.replace('.locked', '')
                )
            
            # Write decrypted file
            with open(original_path, 'wb') as f:
                f.write(decrypted_data)
            
            # Remove encrypted file
            encrypted_path.unlink()
            
            logger.info(f"Decrypted: {encrypted_path.name} → {original_path.name}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to decrypt {encrypted_path}: {str(e)}")
            return False
    
    def decrypt_directory(self, key_file: Optional[Path] = None) -> dict:
        """
        Decrypt all .locked files in the test_files directory.
        
        Args:
            key_file: Path to key file. If None, uses default location.
            
        Returns:
            Dictionary with decryption statistics
        """
        # Load key
        if not self.load_key(key_file):
            return {
                "total": 0,
                "success": 0,
                "failed": 0,
                "error": "Failed to load encryption key"
            }
        
        # Find encrypted files
        encrypted_files = self.find_encrypted_files()
        logger.info(f"Found {len(encrypted_files)} encrypted file(s)")
        
        if len(encrypted_files) == 0:
            logger.warning("No encrypted files found to decrypt")
            return {
                "total": 0,
                "success": 0,
                "failed": 0
            }
        
        # Decrypt each file
        success_count = 0
        fail_count = 0
        
        for encrypted_path in encrypted_files:
            if self.decrypt_file(encrypted_path):
                success_count += 1
            else:
                fail_count += 1
        
        # Remove ransom note if it exists
        ransom_note = self.test_files_dir / "README_RECOVER.txt"
        if ransom_note.exists():
            try:
                ransom_note.unlink()
                logger.info("Ransom note removed")
            except Exception as e:
                logger.warning(f"Could not remove ransom note: {str(e)}")
        
        return {
            "total": len(encrypted_files),
            "success": success_count,
            "failed": fail_count
        }

