from fastapi import FastAPI, UploadFile
import cv2
import numpy as np
from ..camera.frame_processor import process_frame
import uvicorn

app = FastAPI()

@app.post("/analyze")
async def analyze(file: UploadFile):
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if frame is None:
        return {"error": "Invalid image file"}
    result = process_frame(frame)
    return {"result": result}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)