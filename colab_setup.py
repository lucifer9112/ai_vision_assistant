"""
Google Colab setup script for AI Vision Assistant
Run this at the beginning of your Colab notebook
"""

import sys
import os

# Set up the path for imports
colab_project_path = os.path.join(os.getcwd(), 'ai_vision_assistant')
if os.path.exists(colab_project_path):
    sys.path.insert(0, colab_project_path)
else:
    # If running from within the project directory
    sys.path.insert(0, os.getcwd())

print(f"Python path configured: {sys.path[0]}")

# Install/verify dependencies
def setup_colab():
    """Setup function for Google Colab environment"""
    import subprocess
    
    # Install required packages
    packages = [
        'opencv-python',
        'pillow',
        'ultralytics',
        'pyttsx3',
        'fastapi',
        'uvicorn',
        'face-recognition',
        'numpy',
        'torch',
        'scipy',
        'twilio',
        'transformers',
        'accelerate',
        'bitsandbytes'
    ]
    
    print("Installing dependencies...")
    for package in packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✓ {package} already installed")
        except ImportError:
            print(f"Installing {package}...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', package], 
                          capture_output=True)

if __name__ == "__main__":
    setup_colab()
    print("\n✓ Colab environment setup complete!")
    print("Ready to run: from main import *")