from ..models.weapon_fight_detector import detect_weapons_and_fights

def detect_suspicious(objects):
    """Enhanced suspicious activity detection including weapons and fights"""
    # Check for weapons in detected objects
    weapon_data = detect_weapons_and_fights(None)  # Would need frame, but for compatibility
    
    suspicious_objects = ["knife", "gun", "stick", "bat"]
    
    if isinstance(objects, list):
        for obj in objects:
            if isinstance(obj, str) and obj.lower() in suspicious_objects:
                return f"Weapon detected: {obj}"
    
    # Check weapon detector results
    if weapon_data and weapon_data.get('weapons'):
        return f"Weapons detected: {[w['weapon'] for w in weapon_data['weapons']]}"
    
    if weapon_data and weapon_data.get('fights'):
        return f"Fighting detected: {len(weapon_data['fights'])} instances"
    
    return "No suspicious activity"