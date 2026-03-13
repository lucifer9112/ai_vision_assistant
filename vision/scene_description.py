from ..models.vision_model import ask_pixtral

def describe_scene(frame):

    prompt = "Describe everything happening in front of the camera."

    return ask_pixtral(frame, prompt)