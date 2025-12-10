"""
Quick start script for the Lifestyle Coach app.
"""

import sys
import subprocess


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")


def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        sys.exit(1)


def check_env_file():
    """Check if .env file exists."""
    import os
    if not os.path.exists(".env"):
        print("\n⚠️  .env file not found")
        print("Creating .env file from template...")
        try:
            import shutil
            shutil.copy(".env.example", ".env")
            print("✅ .env file created")
            print("⚠️  Please edit .env and add your OPENAI_API_KEY")
            return False
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            sys.exit(1)
    
    # Check if OPENAI_API_KEY is set
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key == "your_openai_api_key_here":
        print("\n⚠️  OPENAI_API_KEY not configured in .env file")
        print("Please add your OpenAI API key to the .env file")
        return False
    
    print("✅ .env file configured")
    return True


def run_app():
    """Run the Streamlit app."""
    print("\n🚀 Starting Lifestyle Coach app...")
    print("Opening in your browser...\n")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "src/app/main_app.py"])


def main():
    """Main setup and run function."""
    print("🏋️ Lifestyle Coach Setup\n")
    print("=" * 50)
    
    check_python_version()
    install_dependencies()
    env_ok = check_env_file()
    
    print("\n" + "=" * 50)
    
    if env_ok:
        print("\n✅ Setup complete!")
        response = input("\nStart the app now? (y/n): ")
        if response.lower() in ['y', 'yes']:
            run_app()
        else:
            print("\nTo start the app later, run:")
            print("  streamlit run src/app/main_app.py")
    else:
        print("\n⚠️  Please complete the configuration steps above, then run:")
        print("  python run.py")


if __name__ == "__main__":
    main()
