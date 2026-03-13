memory = []

def store_scene(data):

    memory.append(data)

    if len(memory) > 100:
        memory.pop(0)