#!/usr/bin/env python3
"""
Quick Colab Runner - Execute this in Google Colab to set up and run the AI Vision Assistant
"""

import sys
import os
import subprocess

def setup_colab():
    """Setup environment for Google Colab"""
    
    # Step 1: Clone repository if not already present
    if not os.path.exists('ai_vision_assistant'):
        print("📦 Cloning repository...")
        subprocess.run(['git', 'clone', 'https://github.com/lucifer9112/ai_vision_assistant.git'], 
                      capture_output=True)
    
    # Step 2: Change to project directory
    project_path = os.path.join(os.getcwd(), 'ai_vision_assistant')
    os.chdir(project_path)
    sys.path.insert(0, project_path)
    
    print(f"✓ Working directory: {os.getcwd()}")
    
    # Step 3: Install dependencies
    print("\n📚 Installing dependencies...")
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-r', 'requirements.txt'],
                  capture_output=False)
    
    print("\n✓ Environment setup complete!")
    print(f"✓ Project path: {project_path}")
    
    return project_path

def run_dashboard(project_path):
    """Run the web dashboard"""
    os.chdir(project_path)
    sys.path.insert(0, project_path)
    
    print("\n🚀 Starting AI Vision Assistant Dashboard...")
    
    try:
        from pyngrok import ngrok
        import uvicorn
        import threading
        from web_dashboard.dashboard import app
        
        # Create public URL
        public_url = ngrok.connect(8080)
        print(f"\n✓ Dashboard available at: {public_url}")
        print(f"  (Copy this URL to your browser)\\n")
        
        # Run server
        uvicorn.run(app, host="0.0.0.0", port=8080)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure pyngrok is installed: !pip install pyngrok")

if __name__ == "__main__":
    print("🔧 AI Vision Assistant - Colab Setup\n")
    
    # Setup
    project_path = setup_colab()
    
    # Run dashboard
    run_dashboard(project_path)