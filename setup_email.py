#!/usr/bin/env python3
"""
Email Setup Script for Voting App
This script helps you configure email settings for OTP sending.
"""

import os

def create_env_file():
    """Create .env file with email configuration"""
    
    print("=== Email Configuration Setup ===")
    print("This will help you set up email for OTP sending.")
    print()
    
    # Get email configuration from user
    email = input("Enter your Gmail address: ").strip()
    app_password = input("Enter your Gmail App Password (not regular password): ").strip()
    
    if not email or not app_password:
        print("❌ Email and App Password are required!")
        return False
    
    # Create .env file content
    env_content = f"""# Email Configuration (Gmail SMTP)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER={email}
EMAIL_HOST_PASSWORD={app_password}

# Blockchain Configuration (Optional)
SHARDEUM_RPC=https://dapps.shardeum.org
CHAIN_ID=8081
RELAYER_PRIVATE_KEY=your-private-key
POLL_CONTRACT_ADDRESS=0x1234567890abcdef
FEEDBACK_CONTRACT_ADDRESS=0xabcdef1234567890
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ .env file created successfully!")
        print("📧 Email configuration saved.")
        print()
        print("📋 Next steps:")
        print("1. Restart your Django server: python manage.py runserver")
        print("2. Test registration - OTP should now be sent to email")
        return True
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def show_gmail_setup_instructions():
    """Show instructions for setting up Gmail App Password"""
    
    print("=== Gmail App Password Setup ===")
    print()
    print("To use Gmail for sending emails, you need to:")
    print()
    print("1. Enable 2-Factor Authentication on your Gmail account")
    print("2. Generate an App Password:")
    print("   - Go to: https://myaccount.google.com/security")
    print("   - Click '2-Step Verification'")
    print("   - Scroll down to 'App passwords'")
    print("   - Select 'Mail' and 'Other (custom name)'")
    print("   - Enter 'Voting App' as the name")
    print("   - Copy the 16-character password")
    print()
    print("3. Use that App Password (not your regular Gmail password)")
    print()

if __name__ == "__main__":
    print("🚀 Voting App Email Setup")
    print("=" * 40)
    print()
    
    # Check if .env already exists
    if os.path.exists('.env'):
        overwrite = input("⚠️  .env file already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("❌ Setup cancelled.")
            exit()
    
    # Show Gmail setup instructions
    show_gmail_setup_instructions()
    
    # Create .env file
    if create_env_file():
        print("🎉 Email setup completed!")
    else:
        print("❌ Email setup failed!")
