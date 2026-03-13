import json
import os

memory = []

def load_memory():
    global memory
    if os.path.exists("memory.json"):
        try:
            with open("memory.json", "r") as f:
                memory = json.load(f)
        except json.JSONDecodeError:
            memory = []
    else:
        memory = []

def save_memory(data):
    memory.append(data)
    try:
        with open("memory.json", "w") as f:
            json.dump(memory, f)
    except Exception as e:
        print(f"Error saving memory: {e}")

# Load memory on import
load_memory()