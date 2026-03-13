import cv2
import numpy as np
from ..models.object_detector import detect_objects
from ..audio.voice_output import speak
import threading
import time

class ObstacleDetector:
    def __init__(self, focal_length=500, known_width=0.2):  # Known width in meters
        self.focal_length = focal_length
        self.known_width = known_width
        self.danger_zones = {
            'critical': 2.0,  # meters
            'warning': 5.0
        }
    
    def detect_obstacles(self, frame):
        """Detect obstacles and estimate distances"""
        # Use object detection for obstacles
        objects = detect_objects(frame)
        
        obstacles = []
        height, width = frame.shape[:2]
        
        # Simple distance estimation using object size (basic approximation)
        for obj in objects:
            if obj.lower() in ['person', 'car', 'chair', 'table', 'wall', 'door']:
                # Estimate distance based on object size in frame
                # This is a simplified model - in reality, you'd use depth sensors
                bbox_size = self._estimate_bbox_size(frame, obj)
                distance = self._estimate_distance(bbox_size)
                
                obstacle = {
                    'object': obj,
                    'distance': distance,
                    'zone': self._classify_zone(distance)
                }
                obstacles.append(obstacle)
        
        return obstacles
    
    def _estimate_bbox_size(self, frame, obj):
        """Estimate bounding box size (simplified)"""
        # In a real implementation, this would come from YOLO bounding boxes
        # For now, return a dummy size
        return 100  # pixels
    
    def _estimate_distance(self, bbox_size):
        """Estimate distance using similar triangles"""
        if bbox_size == 0:
            return float('inf')
        return (self.known_width * self.focal_length) / bbox_size
    
    def _classify_zone(self, distance):
        """Classify obstacle zone"""
        if distance <= self.danger_zones['critical']:
            return 'critical'
        elif distance <= self.danger_zones['warning']:
            return 'warning'
        else:
            return 'safe'
    
    def get_navigation_guidance(self, obstacles):
        """Generate voice guidance based on obstacles"""
        critical_obstacles = [o for o in obstacles if o['zone'] == 'critical']
        warning_obstacles = [o for o in obstacles if o['zone'] == 'warning']
        
        guidance = []
        
        if critical_obstacles:
            guidance.append("Danger! Obstacle ahead at {} meters. Stop immediately.".format(
                min(o['distance'] for o in critical_obstacles)))
        
        if warning_obstacles:
            guidance.append("Caution. Object detected at {} meters.".format(
                min(o['distance'] for o in warning_obstacles)))
        
        if not guidance:
            guidance.append("Path is clear.")
        
        return " ".join(guidance)

def start_navigation_assistant():
    """Start the navigation assistant system"""
    detector = ObstacleDetector()
    
    def navigation_loop():
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Navigation: Camera not available")
            return
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            obstacles = detector.detect_obstacles(frame)
            guidance = detector.get_navigation_guidance(obstacles)
            
            print(f"Navigation: {guidance}")
            speak(guidance)
            
            cv2.imshow("Navigation View", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            
            time.sleep(0.5)  # Update every 0.5 seconds
        
        cap.release()
        cv2.destroyAllWindows()
    
    thread = threading.Thread(target=navigation_loop)
    thread.daemon = True
    thread.start()
    return thread