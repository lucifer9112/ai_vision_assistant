import cv2
import torch
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from ..models.object_detector import detect_objects
from ..models.vision_model import ask_pixtral
import time

class FastVisionPipeline:
    def __init__(self, target_fps=50):
        self.target_fps = target_fps
        self.frame_interval = 1.0 / target_fps
        self.executor = ThreadPoolExecutor(max_workers=4)  # Parallel processing
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.last_frame_time = 0
        
        # GPU memory pool for faster allocations
        if self.device.type == 'cuda':
            torch.cuda.empty_cache()
    
    def optimize_frame(self, frame):
        """Pre-optimize frame for faster processing"""
        # Resize to lower resolution for faster inference
        height, width = frame.shape[:2]
        if width > 640:
            aspect_ratio = height / width
            new_width = 640
            new_height = int(new_width * aspect_ratio)
            frame = cv2.resize(frame, (new_width, new_height))
        
        # Convert to RGB once
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        return frame_rgb
    
    def parallel_inference(self, frame_rgb):
        """Run multiple inferences in parallel"""
        futures = []
        
        # Object detection
        futures.append(self.executor.submit(detect_objects, cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)))
        
        # Scene description (lighter prompt for speed)
        futures.append(self.executor.submit(ask_pixtral, cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR), 
                                          "Quick scene summary"))
        
        # Face detection (if needed)
        # futures.append(self.executor.submit(recognize_faces, cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)))
        
        results = []
        for future in futures:
            try:
                results.append(future.result(timeout=0.1))  # 100ms timeout
            except:
                results.append("Error")
        
        return results
    
    def process_frame_fast(self, frame):
        """Ultra-fast frame processing pipeline"""
        current_time = time.time()
        
        # Frame skipping for target FPS
        if current_time - self.last_frame_time < self.frame_interval:
            return None  # Skip frame
        
        self.last_frame_time = current_time
        
        # Optimize frame
        frame_rgb = self.optimize_frame(frame)
        
        # Parallel inference
        results = self.parallel_inference(frame_rgb)
        
        # Combine results
        analysis = {
            'objects': results[0] if len(results) > 0 else [],
            'scene': results[1] if len(results) > 1 else "Unknown",
            'timestamp': current_time,
            'fps': 1.0 / (current_time - self.last_frame_time) if self.last_frame_time > 0 else 0
        }
        
        return analysis
    
    def get_pipeline_stats(self):
        """Get performance statistics"""
        return {
            'target_fps': self.target_fps,
            'device': str(self.device),
            'gpu_memory': torch.cuda.memory_allocated() if self.device.type == 'cuda' else 0
        }