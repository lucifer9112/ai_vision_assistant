import cv2
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from camera.frame_processor import process_frame
from config import FRAME_SKIP, MAX_CAMERAS
import threading
import time

class MultiCameraManager:
    def __init__(self):
        self.cameras = {}
        self.executor = ThreadPoolExecutor(max_workers=MAX_CAMERAS)
        self.running = False
        self.threads = []

    def add_camera(self, camera_id, source=0):
        """Add a camera stream by ID and source (index or URL)"""
        if camera_id in self.cameras:
            return False
        cap = cv2.VideoCapture(source)
        if not cap.isOpened():
            return False
        self.cameras[camera_id] = {
            'cap': cap,
            'frame_count': 0,
            'last_frame': None,
            'thread': None
        }
        return True

    def remove_camera(self, camera_id):
        """Remove a camera stream"""
        if camera_id in self.cameras:
            self.cameras[camera_id]['cap'].release()
            del self.cameras[camera_id]
            return True
        return False

    def _process_camera_stream(self, camera_id):
        """Process frames from a single camera"""
        camera = self.cameras[camera_id]
        cap = camera['cap']
        
        while self.running and camera_id in self.cameras:
            ret, frame = cap.read()
            if not ret:
                break
            
            camera['last_frame'] = frame
            camera['frame_count'] += 1
            
            if camera['frame_count'] % FRAME_SKIP == 0:
                # Asynchronous processing
                self.executor.submit(self._process_frame_async, camera_id, frame)
            
            time.sleep(0.01)  # Small delay to prevent overwhelming
        
        cap.release()

    def _process_frame_async(self, camera_id, frame):
        """Asynchronously process a frame"""
        try:
            result = process_frame(frame)
            # Store result for dashboard access
            self.cameras[camera_id]['last_result'] = result
        except Exception as e:
            print(f"Error processing frame from camera {camera_id}: {e}")

    def start_all_cameras(self):
        """Start all camera streams"""
        self.running = True
        for camera_id in self.cameras:
            thread = threading.Thread(target=self._process_camera_stream, args=(camera_id,))
            thread.daemon = True
            thread.start()
            self.cameras[camera_id]['thread'] = thread
            self.threads.append(thread)

    def stop_all_cameras(self):
        """Stop all camera streams"""
        self.running = False
        for thread in self.threads:
            thread.join(timeout=1.0)
        self.executor.shutdown(wait=True)
        for camera in self.cameras.values():
            camera['cap'].release()
        cv2.destroyAllWindows()

    def get_camera_status(self):
        """Get status of all cameras"""
        return {cam_id: {
            'active': cam['thread'] is not None and cam['thread'].is_alive(),
            'frame_count': cam['frame_count'],
            'last_result': cam.get('last_result', 'No data')
        } for cam_id, cam in self.cameras.items()}

def start_multi_camera_system():
    """Initialize and start multi-camera system"""
    manager = MultiCameraManager()
    # Example: Add cameras (in real use, this would be configurable)
    manager.add_camera('cam1', 0)  # Default camera
    manager.add_camera('cam2', 1)  # Second camera if available
    manager.start_all_cameras()
    return manager