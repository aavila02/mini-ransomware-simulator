#!/usr/bin/env python3
"""
Mini Ransomware Simulator - Main Entry Point
Educational tool for learning about ransomware behavior.

⚠️  WARNING: This is for educational purposes only!
"""

import argparse
import sys
from pathlib import Path

from utils import setup_logging, validate_safe_path, display_warning, restore_backup
from encrypter import Encrypter
from decrypter import Decrypter


def main():
    """Main entry point for the simulator."""
    
    # Get project root (parent of this script)
    project_root = Path(__file__).parent.resolve()
    test_files_dir = project_root / "test_files"
    keys_dir = project_root / "keys"
    logs_dir = project_root / "logs"
    backup_dir = project_root / "backups"
    
    # Set up logging
    logger = setup_logging(logs_dir)
    
    # Display warning banner
    display_warning()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Mini Ransomware Simulator (Educational Only)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python simulator.py --encrypt --backup    # Encrypt with backup
  python simulator.py --encrypt              # Encrypt all files in test_files/
  python simulator.py --decrypt              # Decrypt using default key
  python simulator.py --decrypt --key keys/key.json  # Decrypt with specific key
  python simulator.py --restore              # Restore from backup
  python simulator.py --logs                 # Show recent log entries
        """
    )
    
    parser.add_argument(
        '--encrypt',
        action='store_true',
        help='Encrypt all files in the test_files directory'
    )
    
    parser.add_argument(
        '--decrypt',
        action='store_true',
        help='Decrypt all .locked files in the test_files directory'
    )
    
    parser.add_argument(
        '--key',
        type=Path,
        help='Path to the encryption key file (for decryption)'
    )
    
    parser.add_argument(
        '--logs',
        action='store_true',
        help='Display recent log entries'
    )
    
    parser.add_argument(
        '--backup',
        action='store_true',
        help='Create a backup before encryption (recommended)'
    )
    
    parser.add_argument(
        '--restore',
        action='store_true',
        help='Restore files from the most recent backup'
    )
    
    args = parser.parse_args()
    
    # Safety check: validate paths
    if not validate_safe_path(test_files_dir, project_root):
        logger.error("Safety check failed: test_files directory is not safe to operate on")
        print("ERROR: Safety check failed. Aborting operation.")
        sys.exit(1)
    
    # Execute requested operation
    if args.encrypt:
        logger.info("=" * 60)
        logger.info("ENCRYPTION PHASE STARTED")
        logger.info("=" * 60)
        
        # Validate test_files directory exists
        if not test_files_dir.exists():
            logger.error(f"Test files directory does not exist: {test_files_dir}")
            print(f"ERROR: Test files directory not found: {test_files_dir}")
            sys.exit(1)
        
        encrypter = Encrypter(test_files_dir, keys_dir, backup_dir)
        results = encrypter.encrypt_directory(create_backup=args.backup)
        
        logger.info("=" * 60)
        logger.info("ENCRYPTION PHASE COMPLETED")
        logger.info(f"Total files: {results['total']}")
        logger.info(f"Successfully encrypted: {results['success']}")
        logger.info(f"Failed: {results['failed']}")
        logger.info("=" * 60)
        
        print(f"\n✓ Encryption complete!")
        print(f"  - Files processed: {results['total']}")
        print(f"  - Successfully encrypted: {results['success']}")
        print(f"  - Failed: {results['failed']}")
        print(f"  - Key saved to: {keys_dir / 'key.json'}")
        if args.backup:
            print(f"  - Backup created in: {backup_dir}")
        print(f"  - Check {test_files_dir / 'README_RECOVER.txt'} for recovery instructions")
        
    elif args.restore:
        logger.info("=" * 60)
        logger.info("RESTORE PHASE STARTED")
        logger.info("=" * 60)
        
        if restore_backup(backup_dir, test_files_dir, logger):
            logger.info("=" * 60)
            logger.info("RESTORE PHASE COMPLETED")
            logger.info("=" * 60)
            print(f"\n✓ Restore complete!")
            print(f"  - Files restored from: {backup_dir}")
        else:
            logger.error("Restore failed")
            print(f"\n✗ Restore failed. Check logs for details.")
            sys.exit(1)
        
    elif args.decrypt:
        logger.info("=" * 60)
        logger.info("DECRYPTION PHASE STARTED")
        logger.info("=" * 60)
        
        # Validate test_files directory exists
        if not test_files_dir.exists():
            logger.error(f"Test files directory does not exist: {test_files_dir}")
            print(f"ERROR: Test files directory not found: {test_files_dir}")
            sys.exit(1)
        
        decrypter = Decrypter(test_files_dir, keys_dir)
        results = decrypter.decrypt_directory(args.key)
        
        logger.info("=" * 60)
        logger.info("DECRYPTION PHASE COMPLETED")
        logger.info(f"Total files: {results['total']}")
        logger.info(f"Successfully decrypted: {results['success']}")
        logger.info(f"Failed: {results['failed']}")
        logger.info("=" * 60)
        
        if 'error' in results:
            print(f"\n✗ Decryption failed: {results['error']}")
            sys.exit(1)
        
        print(f"\n✓ Decryption complete!")
        print(f"  - Files processed: {results['total']}")
        print(f"  - Successfully decrypted: {results['success']}")
        print(f"  - Failed: {results['failed']}")
        
    elif args.logs:
        log_file = logs_dir / "activity.log"
        if log_file.exists():
            print(f"\nRecent log entries from {log_file}:\n")
            print("-" * 60)
            with open(log_file, 'r') as f:
                lines = f.readlines()
                # Show last 50 lines
                for line in lines[-50:]:
                    print(line.rstrip())
            print("-" * 60)
        else:
            print(f"No log file found at {log_file}")
    
    else:
        parser.print_help()
        print("\n⚠️  No operation specified. Use --encrypt, --decrypt, --restore, or --logs")


if __name__ == "__main__":
    main()

