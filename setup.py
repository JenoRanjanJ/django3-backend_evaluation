#!/usr/bin/env python
"""
School Management System - Quick Setup Guide

This script helps set up and run the School Management System.
"""

import os
import sys
import subprocess

def run_command(cmd, description):
    """Run a command and display status"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    result = os.system(cmd)
    if result == 0:
        print(f"✅ {description} - Success!")
    else:
        print(f"❌ {description} - Failed!")
        return False
    return True

def main():
    """Main setup function"""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║        🎓 SCHOOL MANAGEMENT SYSTEM - SETUP WIZARD 🎓      ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and not (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    ):
        print("⚠️  Virtual environment not activated!")
        print("Please activate: .venv\\Scripts\\activate (Windows)")
        print("Or: source .venv/bin/activate (macOS/Linux)")
        sys.exit(1)
    
    print("✅ Virtual environment detected!\n")
    
    steps = [
        ("pip install -r requirements.txt", "Installing Dependencies"),
        ("python manage.py makemigrations", "Creating Migrations"),
        ("python manage.py migrate", "Applying Migrations"),
        ("python manage.py create_sample_data", "Creating Sample Data"),
    ]
    
    for cmd, desc in steps:
        if not run_command(cmd, desc):
            print(f"\n❌ Setup failed at: {desc}")
            sys.exit(1)
    
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║              ✅ SETUP COMPLETED SUCCESSFULLY! ✅           ║
    ╚════════════════════════════════════════════════════════════╝
    
    🚀 To start the development server, run:
    
        python manage.py runserver
    
    📱 Then visit: http://127.0.0.1:8000/
    
    🔐 LOGIN CREDENTIALS:
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    Admin     │ Username: admin      │ Password: admin123
    Teacher   │ Username: EMP001     │ Password: defaultpass123
    Student   │ Username: STU001     │ Password: defaultpass123
    ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    
    📚 USEFUL COMMANDS:
    
    # Create superuser
    python manage.py createsuperuser
    
    # Access Django admin
    python manage.py runserver
    Then visit: http://127.0.0.1:8000/admin/
    
    # Reset database (WARNING: Deletes all data)
    rm db.sqlite3
    python manage.py migrate
    python manage.py create_sample_data
    
    # Collect static files
    python manage.py collectstatic
    
    📖 For more information, read README.md
    
    Happy coding! 🎉
    """)

if __name__ == "__main__":
    main()
