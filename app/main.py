from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from ultralytics import YOLO
import numpy as np
import cv2
import io

app = FastAPI(title="Helmet Detection API")

# Model load karo
model = YOLO("best.pt")

@app.get("/")
def home():
    return {"message": "Helmet Detection API is running!"}

@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    # Image read karo
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Detection karo
    results = model(image)
    
    # Results parse karo
    detections = []
    for r in results:
        for box in r.boxes:
            detections.append({
                "class": model.names[int(box.cls)],
                "confidence": float(box.conf),
                "bbox": box.xyxy[0].tolist()
            })
    
    return JSONResponse({
        "detections": detections,
        "total_objects": len(detections)
    })