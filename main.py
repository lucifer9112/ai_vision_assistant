import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from camera.camera_stream import start_camera
from camera.frame_processor import process_frame
from camera.multi_camera import start_multi_camera_system
from navigation.obstacle_detection import start_navigation_assistant
from web_dashboard.dashboard import app
import uvicorn
import threading

def surveillance_mode():
    """Single camera surveillance mode"""
    print("Starting single camera surveillance...")
    start_camera(process_frame)

def multi_surveillance_mode():
    """Multi-camera surveillance mode"""
    print("Starting multi-camera surveillance...")
    manager = start_multi_camera_system()
    
    try:
        while True:
            pass  # Keep running
    except KeyboardInterrupt:
        manager.stop_all_cameras()

def navigation_mode():
    """AI glasses navigation mode"""
    print("Starting navigation assistant...")
    thread = start_navigation_assistant()
    thread.join()

def dashboard_mode():
    """Web dashboard mode"""
    print("Starting web dashboard...")
    uvicorn.run(app, host="0.0.0.0", port=8080)

def main():
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == "multi":
            multi_surveillance_mode()
        elif mode == "navigation":
            navigation_mode()
        elif mode == "dashboard":
            dashboard_mode()
        else:
            print("Usage: python main.py [multi|navigation|dashboard]")
            print("Default: single camera surveillance")
            surveillance_mode()
    else:
        surveillance_mode()

if __name__ == "__main__":
    main()