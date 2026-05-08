#!/usr/bin/env python3
"""
Finance Hub Initializer Script
Initializes user financial profile and data structure
"""

import json
import os
from datetime import datetime
from pathlib import Path
import sys

def get_user_input(prompt: str, options: list = None) -> str:
    """Get user input with optional validation against options"""
    while True:
        user_input = input(prompt).strip()
        if options and user_input not in options:
            print(f"Invalid choice. Please select from: {', '.join(options)}")
            continue
        return user_input

def create_directories(data_dir: str) -> bool:
    """Create necessary directory structure"""
    try:
        dirs = [
            data_dir,
            f"{data_dir}/transactions",
            f"{data_dir}/receipts",
            f"{data_dir}/reports",
            f"{data_dir}/cache"
        ]
        for dir_path in dirs:
            Path(dir_path).mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        print(f"❌ Error creating directories: {e}")
        return False

def get_default_categories(mode: str) -> list:
    """Return default categories based on mode"""
    common = ["Comida", "Transporte", "Vivienda", "Salud", "Servicios", "Otros"]
    income = ["Ingresos"]
    
    if mode == "personal":
        return common + income
    else:  # enterprise
        enterprise_cats = [
            "Salarios", "Servicios", "Inventario", "Viajero", 
            "Operaciones", "Ingresos", "Marketing", "Otros"
        ]
        return enterprise_cats

def create_profile(data_dir: str, mode: str, currency: str, categories: list) -> dict:
    """Create user profile dictionary"""
    now = datetime.utcnow().isoformat() + "Z"
    
    profile = {
        "mode": mode,
        "currency": currency,
        "categories": categories,
        "created_at": now,
        "updated_at": now,
        "data_dir": data_dir
    }
    
    return profile

def save_profile(data_dir: str, profile: dict) -> bool:
    """Save profile to JSON file"""
    try:
        profile_path = f"{data_dir}/user_profile.json"
        with open(profile_path, 'w') as f:
            json.dump(profile, f, indent=2)
        return True
    except Exception as e:
        print(f"❌ Error saving profile: {e}")
        return False

def init_current_month_file(data_dir: str) -> bool:
    """Create empty transaction file for current month"""
    try:
        now = datetime.utcnow()
        month_file = f"{data_dir}/transactions/{now.strftime('%Y-%m')}.json"
        
        if not os.path.exists(month_file):
            transactions = {
                "month": now.strftime("%Y-%m"),
                "transactions": [],
                "created_at": datetime.utcnow().isoformat() + "Z"
            }
            with open(month_file, 'w') as f:
                json.dump(transactions, f, indent=2)
        
        return True
    except Exception as e:
        print(f"❌ Error creating month file: {e}")
        return False

def display_summary(profile: dict) -> None:
    """Display profile summary"""
    print("\n✅ Profile Created Successfully!\n")
    print(f"Mode:       {profile['mode'].upper()}")
    print(f"Currency:   {profile['currency']}")
    print(f"Categories: {', '.join(profile['categories'])}")
    print(f"Data Dir:   {profile['data_dir']}")
    print(f"\nReady to use! Try these next:")
    print("  • Upload a receipt: /receipt-processor")
    print("  • Analyze finances: /analytics")
    print("  • Generate report: /report-generator")

def main():
    """Main initialization flow"""
    
    # Expand data directory path
    data_dir = os.path.expanduser("~/hermes-finance-data")
    
    # Check if profile exists
    profile_path = f"{data_dir}/user_profile.json"
    if os.path.exists(profile_path):
        print("\n⚠️  Profile already exists at", profile_path)
        action = get_user_input("What would you like to do? (update/reset/keep): ", 
                               ["update", "reset", "keep"]).lower()
        
        if action == "keep":
            print("Keeping current profile.")
            sys.exit(0)
        elif action == "reset":
            import shutil
            try:
                shutil.rmtree(data_dir)
                print("✓ Previous profile deleted.")
            except Exception as e:
                print(f"Error deleting profile: {e}")
                sys.exit(1)
    
    print("\n" + "="*50)
    print("FINANCE HUB INITIALIZER")
    print("="*50)
    
    # Step 1: Choose mode
    print("\n📋 What type of financial management?\n")
    print("1. Personal   - Individual budgeting, expense tracking")
    print("2. Enterprise - Business accounting, P&L analysis\n")
    
    mode_choice = get_user_input("Select (1 or 2): ", ["1", "2"])
    mode = "personal" if mode_choice == "1" else "enterprise"
    
    # Step 2: Choose currency
    print("\n💱 What's your primary currency?\n")
    print("Examples: USD, EUR, MXN, GBP, AUD, CAD, JPY")
    currency = get_user_input("Currency code: ").upper()
    
    # Step 3: Setup categories
    print("\n📂 Setting up categories...\n")
    default_cats = get_default_categories(mode)
    print(f"Predefined categories: {', '.join(default_cats)}\n")
    
    custom_input = input("Add custom categories? (comma-separated, or press Enter to skip): ").strip()
    custom_cats = [cat.strip() for cat in custom_input.split(",")] if custom_input else []
    
    categories = default_cats + custom_cats
    
    # Step 4: Create directories
    print("\n🔨 Creating directory structure...")
    if not create_directories(data_dir):
        print("Failed to create directories.")
        sys.exit(1)
    
    # Step 5: Create and save profile
    profile = create_profile(data_dir, mode, currency, categories)
    if not save_profile(data_dir, profile):
        print("Failed to save profile.")
        sys.exit(1)
    
    # Step 6: Initialize current month file
    if not init_current_month_file(data_dir):
        print("Warning: Could not create current month file.")
    
    # Step 7: Display summary
    display_summary(profile)
    print()

if __name__ == "__main__":
    main()
