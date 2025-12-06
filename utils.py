"""
Utility functions for the Mini Ransomware Simulator.
Handles logging, file scanning, safety checks, and backups.
"""

import os
import shutil
import logging
from pathlib import Path
from typing import List, Optional
from datetime import datetime


def setup_logging(log_dir: Path) -> logging.Logger:
    """
    Set up logging configuration.
    
    Args:
        log_dir: Directory where log files will be stored
        
    Returns:
        Configured logger instance
    """
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "activity.log"
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    return logging.getLogger(__name__)


def scan_files(directory: Path, exclude_extensions: List[str] = None) -> List[Path]:
    """
    Recursively scan a directory for files.
    
    Args:
        directory: Directory to scan
        exclude_extensions: List of file extensions to exclude (e.g., ['.locked'])
        
    Returns:
        List of file paths found
    """
    if exclude_extensions is None:
        exclude_extensions = ['.locked']
    
    files = []
    
    if not directory.exists():
        return files
    
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            file_path = Path(root) / filename
            
            # Skip excluded extensions
            if any(file_path.suffix == ext for ext in exclude_extensions):
                continue
            
            # Skip the ransom note itself
            if filename == "README_RECOVER.txt":
                continue
            
            files.append(file_path)
    
    return files


def validate_safe_path(target_path: Path, project_root: Path) -> bool:
    """
    Validate that a path is safe to operate on (within project directory).
    
    Args:
        target_path: Path to validate
        project_root: Root directory of the project
        
    Returns:
        True if path is safe, False otherwise
    """
    try:
        # Resolve absolute paths
        target_abs = target_path.resolve()
        project_abs = project_root.resolve()
        
        # Check if target is within project root
        if not str(target_abs).startswith(str(project_abs)):
            return False
        
        # Additional safety: refuse root-level directories
        if target_abs == Path('/') or target_abs == Path('C:\\'):
            return False
        
        return True
    except Exception:
        return False


def create_backup(source_dir: Path, backup_dir: Path, logger: Optional[logging.Logger] = None) -> bool:
    """
    Create a backup of files before encryption.
    
    Args:
        source_dir: Directory to backup
        backup_dir: Directory where backup will be stored
        logger: Optional logger instance
        
    Returns:
        True if backup succeeded, False otherwise
    """
    try:
        if not source_dir.exists():
            if logger:
                logger.warning(f"Source directory does not exist: {source_dir}")
            return False
        
        # Create backup directory with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = backup_dir / f"backup_{timestamp}"
        backup_path.mkdir(parents=True, exist_ok=True)
        
        # Copy all files recursively
        for root, dirs, files in os.walk(source_dir):
            # Calculate relative path
            rel_path = Path(root).relative_to(source_dir)
            dest_dir = backup_path / rel_path
            dest_dir.mkdir(parents=True, exist_ok=True)
            
            for file in files:
                # Skip .locked files and ransom notes
                if file.endswith('.locked') or file == "README_RECOVER.txt":
                    continue
                
                src_file = Path(root) / file
                dest_file = dest_dir / file
                shutil.copy2(src_file, dest_file)
        
        if logger:
            logger.info(f"Backup created: {backup_path}")
        
        return True
        
    except Exception as e:
        if logger:
            logger.error(f"Failed to create backup: {str(e)}")
        return False


def restore_backup(backup_dir: Path, target_dir: Path, logger: Optional[logging.Logger] = None) -> bool:
    """
    Restore files from a backup.
    
    Args:
        backup_dir: Directory containing backups
        target_dir: Directory where files will be restored
        logger: Optional logger instance
        
    Returns:
        True if restore succeeded, False otherwise
    """
    try:
        if not backup_dir.exists():
            if logger:
                logger.error(f"Backup directory does not exist: {backup_dir}")
            return False
        
        # Find the most recent backup
        backups = sorted([d for d in backup_dir.iterdir() if d.is_dir() and d.name.startswith('backup_')])
        
        if not backups:
            if logger:
                logger.error("No backups found")
            return False
        
        latest_backup = backups[-1]
        
        if logger:
            logger.info(f"Restoring from backup: {latest_backup}")
        
        # Clear target directory (but keep structure)
        if target_dir.exists():
            for item in target_dir.iterdir():
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    shutil.rmtree(item)
        else:
            target_dir.mkdir(parents=True, exist_ok=True)
        
        # Copy files from backup
        shutil.copytree(latest_backup, target_dir, dirs_exist_ok=True)
        
        if logger:
            logger.info(f"Restore completed from {latest_backup}")
        
        return True
        
    except Exception as e:
        if logger:
            logger.error(f"Failed to restore backup: {str(e)}")
        return False


def display_warning():
    """Display a warning banner when the simulator is launched."""
    banner = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║        ⚠️  MINI RANSOMWARE SIMULATOR (EDUCATIONAL ONLY)  ⚠️   ║
    ║                                                               ║
    ║  This tool is for educational purposes only.                 ║
    ║  It will ONLY operate on files in the test_files directory.  ║
    ║  All encryption is reversible with the provided key.          ║
    ║                                                               ║
    ║  DO NOT use this tool on production systems or real data!    ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)

