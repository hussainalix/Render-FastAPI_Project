from fastapi import FastAPI, File, UploadFile
import cv2
import numpy as np
from ultralytics import YOLO

app = FastAPI()

model = YOLO("yolov8n.pt")  # YOLOv8 model ko load karna (pre-trained weights ke saath)

@app.post("/detect-objects")

async def detect_objects(file: UploadFile = File(...)):
    """
    Asynchronous endpoint jo live network se image files catch karta hai
    aur unhe YOLOv8 model ke zariye object detection ke liye process karta hai.
    """
    
    # STEP 1: INTERNET BYTES STREAM CAPTURE
    contents = await file.read()
    
    # STEP 2: RAW BUFFER TO NUMPY ARRAY CONVERSION
    nparr = np.frombuffer(contents, np.uint8)
    
    # STEP 3: DECOMPRESSION & IMAGE DECODING (The OpenCV Engine)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    results = model.predict(source= img, conf= 0.25)

    detections = []

    for result in results:
        boxes = result.boxes
        for box in boxes:
            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])
            cords = box.xyxy[0].tolist()

            detections.append({
                "object_type": class_name,
                "confidence_score": round(confidence, 2),
                "box_cordinates": [round(c) for c in cords]

            })
    return {
        "status": "Success",
        "total_objects_found": len(detections),
        "predictions": detections
    }

   