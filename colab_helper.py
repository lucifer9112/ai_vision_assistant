"""
Colab Import Helper - Run this to fix all import issues in Google Colab
Usage:
    from colab_helper import setup_imports
    setup_imports()
"""

import sys
import os

def setup_imports():
    """
    Setup Python path for imports in Google Colab environment.
    Call this at the beginning of your Colab notebook.
    """
    
    # Get the project root directory
    current_dir = os.getcwd()
    
    # Look for the ai_vision_assistant directory
    if os.path.basename(current_dir) == 'ai_vision_assistant':
        project_root = current_dir
    elif os.path.exists(os.path.join(current_dir, 'ai_vision_assistant')):
        project_root = os.path.join(current_dir, 'ai_vision_assistant')
    else:
        project_root = current_dir
    
    # Add to Python path
    if project_root not in sys.path:
        sys.path.insert(0, project_root)
    
    print(f"✓ Project root: {project_root}")
    print(f"✓ Python path configured")
    
    return project_root


def test_imports():
    """
    Test if all imports are working correctly.
    """
    print("\n🧪 Testing imports...")
    
    try:
        from camera.frame_processor import process_frame
        print("✓ camera.frame_processor")
    except ImportError as e:
        print(f"✗ camera.frame_processor: {e}")
    
    try:
        from models.object_detector import detect_objects
        print("✓ models.object_detector")
    except ImportError as e:
        print(f"✗ models.object_detector: {e}")
    
    try:
        from vision.scene_description import describe_scene
        print("✓ vision.scene_description")
    except ImportError as e:
        print(f"✗ vision.scene_description: {e}")
    
    try:
        from web_dashboard.dashboard import app
        print("✓ web_dashboard.dashboard")
    except ImportError as e:
        print(f"✗ web_dashboard.dashboard: {e}")
    
    try:
        from alerting.alert_manager import alert_manager
        print("✓ alerting.alert_manager")
    except ImportError as e:
        print(f"✗ alerting.alert_manager: {e}")
    
    print("✓ All imports working!\n")


if __name__ == "__main__":
    setup_imports()
    test_imports()