# Google Colab Quick Start Guide

## Quick Setup (3 Steps)

### Step 1: Open Colab Notebook
Click here: [Open AI Vision Assistant in Colab](https://colab.research.google.com/github/lucifer9112/ai_vision_assistant/blob/main/AI_Vision_Assistant_Colab.ipynb)

Or manually open Google Colab and upload the `AI_Vision_Assistant_Colab.ipynb` file.

### Step 2: Run Setup Cell
Execute the first cell to clone the repository and install all dependencies:

```python
!git clone https://github.com/lucifer9112/ai_vision_assistant.git
%cd ai_vision_assistant
!pip install -q -r requirements.txt
!pip install -q pyngrok
```

### Step 3: Configure Python Path
Run this cell to set up module imports:

```python
import sys
import os

project_root = os.getcwd()
sys.path.insert(0, project_root)
print(f"✓ Project root: {project_root}")
```

## Usage Options

### Option 1: Run Complete Auto-Setup (Recommended)

```python
# Single cell - does everything automatically
!git clone https://github.com/lucifer9112/ai_vision_assistant.git
%cd ai_vision_assistant

import sys
sys.path.insert(0, os.getcwd())

!pip install -q -r requirements.txt
!pip install -q pyngrok

from pyngrok import ngrok
import uvicorn
from web_dashboard.dashboard import app

public_url = ngrok.connect(8080)
print(f"Dashboard URL: {public_url}")

uvicorn.run(app, host="0.0.0.0", port=8080)
```

### Option 2: Run via Python Script

```python
!git clone https://github.com/lucifer9112/ai_vision_assistant.git
%cd ai_vision_assistant

# Run the Colab runner script
!python run_in_colab.py
```

### Option 3: Test Individual Components

```python
# Test frame processing
import sys
sys.path.insert(0, os.getcwd())

import cv2
import numpy as np
from camera.frame_processor import process_frame

# Create test frame
test_frame = np.zeros((480, 640, 3), dtype=np.uint8)
test_frame[100:200, 200:400] = [0, 255, 0]

result = process_frame(test_frame)
print(result)
```

## Features Available in Colab

✓ **Web Dashboard** - Real-time monitoring interface  
✓ **Multi-camera support** - Manage multiple camera streams  
✓ **GPU acceleration** - Use Colab's free Tesla GPU  
✓ **Behavior analysis** - Detect abnormal activities  
✓ **Weapon detection** - Identify weapons and fights  
✓ **Scene memory** - Store and retrieve historical data  
✓ **Alert system** - Configure email/SMS alerts  

## GPU Configuration

Check GPU availability:
```python
import torch
print(f"GPU Available: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
```

## Enable GPU for Colab

1. Go to **Runtime** menu
2. Select **Change runtime type**
3. Set **Hardware accelerator** to **GPU**
4. Click **Save**

## Troubleshooting

### ModuleNotFoundError
If you get `ModuleNotFoundError: No module named 'models'`:

```python
import sys
import os
sys.path.insert(0, os.getcwd())
```

Run this before importing project modules.

### Import Issues

Ensure you're in the correct directory:
```python
import os
%cd ai_vision_assistant
print(os.getcwd())
```

### CUDA/GPU Issues

If CUDA is not available, the system automatically falls back to CPU:
```python
import torch
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")
```

### Pyngrok Token Required

For persistent public URLs:
1. Sign up at [ngrok.com](https://ngrok.com)
2. Get your authtoken
3. In Colab:

```python
from pyngrok import ngrok
ngrok.set_auth_token("YOUR_TOKEN_HERE")
public_url = ngrok.connect(8080)
```

## Example Notebook Flow

```python
# Cell 1: Setup
!git clone https://github.com/lucifer9112/ai_vision_assistant.git
%cd ai_vision_assistant
!pip install -q -r requirements.txt

# Cell 2: Configure path
import sys
sys.path.insert(0, os.getcwd())

# Cell 3: Run tests
from camera.frame_processor import process_frame
import numpy as np

test_frame = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
result = process_frame(test_frame)

# Cell 4: Start dashboard
!pip install -q pyngrok
from pyngrok import ngrok
import uvicorn
from web_dashboard.dashboard import app

url = ngrok.connect(8080)
print(f"Open: {url}")
uvicorn.run(app, host="0.0.0.0", port=8080)
```

## Performance Tips for Colab

1. **Use GPU** - Essential for fast inference
2. **Reduce FRAME_SKIP** - Process more frames with GPU acceleration
3. **Monitor memory** - Use `!nvidia-smi` to check GPU memory
4. **Restart kernel** - If memory issues occur: **Kernel > Restart Kernel**

## Access Dashboard

Once running, you'll see a URL like:
```
https://a1b2c3d4e5f6.ngrok.io
```

Open this in your browser to access the monitoring dashboard with:
- Camera status
- Real-time alerts
- Scene memory logs

## Support

For issues or questions:
- Check the [GitHub repository](https://github.com/lucifer9112/ai_vision_assistant)
- Review error messages carefully
- Ensure GPU is enabled for best performance