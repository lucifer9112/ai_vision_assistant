# AI Vision Assistant

AI Vision Assistant is a Python-based computer vision project for camera surveillance, object detection, behavior analysis, face recognition, emotion detection, navigation assistance, alerts, a FastAPI image-analysis endpoint, and a simple web dashboard.

The project is designed to run in two ways:

- Locally on Windows, preferably with Python 3.11.
- On Google Colab, preferably with a GPU runtime.

Some advanced features are optional. The core project can run on CPU, while Pixtral via Unsloth requires a CUDA GPU.

## Features

- Object detection using YOLOv8.
- Object bounding boxes and simple obstacle distance estimation.
- Weapon and fight detection helpers.
- Human behavior analysis using YOLO pose models.
- Optional Pixtral scene description through Unsloth on CUDA/GPU.
- Optional face recognition through `face-recognition`.
- Optional emotion detection through DeepFace.
- Text-to-speech output through `pyttsx3`.
- Alert manager for email/SMS-style alert hooks.
- FastAPI `/analyze` endpoint for uploaded image analysis.
- Web dashboard for camera status, recent alerts, and scene memory.
- System test script to validate important components.

## Project Structure

```text
ai_vision_assistant/
  alerting/          Alert manager and alert history
  audio/             Text-to-speech helpers
  camera/            Camera stream, multi-camera manager, frame processing
  chatbot/           Vision chatbot helper
  database/          Memory/database helpers
  mobile_api/        FastAPI image analysis API
  models/            Object, vision, face, emotion, weapon/fight models
  navigation/        Obstacle detection and navigation assistant
  utils/             Fast processing pipeline and helpers
  vision/            Scene description, memory, behavior, suspicious checks
  web_dashboard/     FastAPI dashboard app
  config.py          Main configuration values
  main.py            Entry point for local modes
  requirements.txt   Local/Windows runtime dependencies
  requirements-gpu.txt Optional GPU and heavy AI dependencies
  test_system.py     End-to-end system test
```

## Requirements

Recommended local setup:

- Windows 10 or 11
- Python 3.11
- Webcam for camera modes
- Internet access on first run so Ultralytics can download YOLO weights

Recommended Colab setup:

- Google Colab GPU runtime, for example T4 GPU
- Use `requirements-gpu.txt` only when you actually need the GPU/Pixtral extras

## Local Windows Setup

Open PowerShell in the project directory:

```powershell
Set-Location B:\VisionAI\ai_vision_assistant
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Create and activate the virtual environment:

```powershell
if (-not (Test-Path .\venv\Scripts\Activate.ps1)) {
    py -3.11 -m venv .\venv
}

.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the system test:

```powershell
$env:AI_VISION_DISABLE_TTS = "1"
python test_system.py
```

Expected result:

```text
8/8 tests passed
```

Optional packages such as `unsloth`, `deepface`, and `face-recognition` may show as unavailable. That is okay for the local CPU setup.

## Running Locally

### Web Dashboard

```powershell
python main.py dashboard
```

Open this URL:

```text
http://127.0.0.1:8080
```

### Single Camera Surveillance

```powershell
python main.py
```

Press `q` in the OpenCV camera window to stop.

### Multi-Camera Mode

```powershell
python main.py multi
```

### Navigation Assistant

```powershell
python main.py navigation
```

### FastAPI Image Analysis API

Run the API server:

```powershell
python -m uvicorn mobile_api.api_server:app --host 127.0.0.1 --port 8000
```

Endpoint:

```text
POST http://127.0.0.1:8000/analyze
```

The request should contain an image file field named `file`.

## Google Colab Setup

In Colab, first enable GPU:

```text
Runtime -> Change runtime type -> Hardware accelerator -> T4 GPU -> Save
```

Check GPU:

```python
!nvidia-smi
```

### Option 1: Clone From GitHub

Use this only if your latest local fixes are pushed to GitHub.

```python
%cd /content
!git clone https://github.com/lucifer9112/ai_vision_assistant.git
%cd /content/ai_vision_assistant
```

### Option 2: Upload Your Fixed Project Zip

Use this if the latest fixed code is still only on your PC.

```python
from google.colab import files
uploaded = files.upload()
```

Then unzip:

```python
%cd /content
!unzip -q ai_vision_assistant.zip
%cd /content/ai_vision_assistant
```

### Install Colab Dependencies

For basic Colab testing:

```python
!python -m pip install --upgrade pip
!pip install -r requirements.txt
```

For GPU/Pixtral/Unsloth features:

```python
!pip install -r requirements-gpu.txt
```

Run system test:

```python
import os
os.environ["AI_VISION_DISABLE_TTS"] = "1"

!python test_system.py
```

### Run Dashboard in Colab

Install ngrok:

```python
!pip install pyngrok
```

Start dashboard:

```python
from pyngrok import ngrok
import uvicorn
from web_dashboard.dashboard import app

public_url = ngrok.connect(8080)
print("Dashboard URL:", public_url)

uvicorn.run(app, host="0.0.0.0", port=8080)
```

Open the printed ngrok URL in your browser.

Important Colab note: normal webcam mode with `cv2.VideoCapture(0)` and `cv2.imshow()` usually does not work directly in Colab. Use uploaded images, the dashboard/API flow, or a custom Colab JavaScript webcam capture cell.

## Optional GPU Setup

Install these only in CUDA/GPU environments:

```powershell
python -m pip install -r requirements-gpu.txt
```

`requirements-gpu.txt` includes:

- `unsloth`
- `transformers`
- `accelerate`
- `bitsandbytes`
- `face-recognition`
- `deepface`

On many Windows machines, these packages can require CUDA, native build tools, or extra TensorFlow/Keras compatibility packages. The default `requirements.txt` intentionally avoids them.

## Configuration

Main settings are in `config.py`.

Useful environment variables:

```powershell
$env:AI_VISION_DEVICE = "cpu"
$env:AI_VISION_DISABLE_TTS = "1"
```

`AI_VISION_DEVICE` can be set to `cpu` or `cuda`.

`AI_VISION_DISABLE_TTS=1` disables spoken output, useful while testing.

## Model Weights

The first YOLO run may download these files:

```text
yolov8n.pt
yolov8n-pose.pt
```

They are model weight files and should not be committed to Git. They are ignored by `.gitignore`.

## Troubleshooting

### Unsloth GPU Error

Error:

```text
Unsloth cannot find any torch accelerator? You need a GPU.
```

Meaning:

- Unsloth needs a CUDA GPU.
- On local CPU machines, Pixtral scene description is skipped.
- The rest of the project can still run.

Fix:

- Use Google Colab with GPU.
- Or keep using local CPU mode without Pixtral.

### DeepFace `tf-keras` Error

Error:

```text
This requires tf-keras package.
```

Meaning:

- DeepFace/TensorFlow/Keras versions are not compatible.
- Emotion detection will be skipped unless fixed.

Optional fix:

```powershell
python -m pip install tf-keras
```

### `face_recognition` Missing

Error:

```text
No module named 'face_recognition'
```

Meaning:

- Face recognition is optional.
- On Windows it may require native build tools and dlib support.

The app will continue without face recognition.

### Camera Not Opening

If camera mode prints:

```text
Error: Could not open camera
```

Try:

- Close other apps using the webcam.
- Check Windows camera permissions.
- Try a different camera index in code, for example `cv2.VideoCapture(1)`.

### PowerShell Activation Blocked

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Dashboard Port Already Used

If port `8080` is busy, run dashboard directly with another port:

```powershell
python -m uvicorn web_dashboard.dashboard:app --host 127.0.0.1 --port 8081
```

Then open:

```text
http://127.0.0.1:8081
```

## Recommended Daily Commands

Local testing:

```powershell
Set-Location B:\VisionAI\ai_vision_assistant
.\venv\Scripts\Activate.ps1
$env:AI_VISION_DISABLE_TTS = "1"
python test_system.py
```

Dashboard:

```powershell
python main.py dashboard
```

Camera mode:

```powershell
python main.py
```

## Notes

- CPU mode is enough for object detection, dashboard, API testing, and many checks.
- GPU mode is recommended for Pixtral/Unsloth and faster inference.
- Colab is best for GPU experiments.
- Local Windows is best for webcam testing.
