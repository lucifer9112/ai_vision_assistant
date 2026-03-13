from ..vision.scene_description import describe_scene
from ..models.object_detector import detect_objects
from ..models.face_recognizer import recognize_faces
from ..models.emotion_model import detect_emotion
from ..vision.suspicious_activity import detect_suspicious
from ..vision.behavior_analysis import analyze_behavior
from ..models.weapon_fight_detector import detect_weapons_and_fights
from ..audio.voice_output import speak
from ..vision.scene_memory import store_scene
from ..alerting.alert_manager import send_alert
from ..utils.fast_pipeline import FastVisionPipeline

# Initialize fast pipeline
fast_pipeline = FastVisionPipeline()

def process_frame(frame):
    try:
        # Use fast pipeline for optimized processing
        fast_result = fast_pipeline.process_frame_fast(frame)
        if fast_result is None:
            return "Frame skipped for performance"
        
        scene = fast_result.get('scene', 'Unknown')
        objects = fast_result.get('objects', [])
        
        # Additional analyses
        faces = recognize_faces(frame)
        emotion = detect_emotion(frame)
        
        # New advanced detections
        behaviors = analyze_behavior(frame)
        weapon_fight_data = detect_weapons_and_fights(frame)
        
        # Check for alerts
        if weapon_fight_data['weapons']:
            send_alert('weapon', f"Weapons detected: {weapon_fight_data['weapons']}")
        if weapon_fight_data['fights']:
            send_alert('fight', f"Fighting detected: {weapon_fight_data['fights']}")
        if behaviors:
            send_alert('suspicious', f"Abnormal behavior: {behaviors}")
        
        suspicious = detect_suspicious(objects + [w['weapon'] for w in weapon_fight_data['weapons']]) if isinstance(objects, list) else "Unable to check"
        
        report = f"""
Scene: {scene}
Objects detected: {objects}
Faces: {faces}
Emotion: {emotion}
Suspicious Activity: {suspicious}
Abnormal Behaviors: {behaviors}
Weapons/Fights: {weapon_fight_data}
FPS: {fast_result.get('fps', 0):.1f}
"""

        print(report)

        try:
            speak(report)
        except Exception as e:
            print(f"Error speaking: {e}")

        try:
            store_scene(report)
        except Exception as e:
            print(f"Error storing scene: {e}")

        return report
    except Exception as e:
        error_msg = f"Error in frame processing: {e}"
        print(error_msg)
        return error_msg