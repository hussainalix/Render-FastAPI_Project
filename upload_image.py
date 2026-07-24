from fastapi import FastAPI, File, UploadFile
import cv2
import numpy as np

# =============================================================================
# APPLICATION ROOT INSTANTIATION
# =============================================================================
app = FastAPI()

# =============================================================================
# IMAGE UPLOAD & OPENCV INGESTION PIPELINE
# =============================================================================

# KAB: Jab client (Streamlit web app) se koi tasweer model inference ke liye submit ho.
# KYUN: HTTP GET requests heavy media files carry nahi kar sakti, isliye POST method lazmi hai.
@app.post("/upload-image")
async def process_image(file: UploadFile = File(...)):
    """
    Asynchronous endpoint jo live network se image files catch karta hai
    aur unhe bina crash kiye OpenCV matrix structure mein decode karta hai.
    """
    
    # STEP 1: INTERNET BYTES STREAM CAPTURE
    # KAB: Jab file server par pounche.
    # KYUN: Network se raw data hamesha stream (bytes) ki surat mein aata hai.
    # 'await' lagana zaroori hai taake jab tak heavy image read ho rahi ho, server free rahe.
    contents = await file.read()
    
    # STEP 2: RAW BUFFER TO NUMPY ARRAY CONVERSION
    # KYUN: Buffer bytes par direct mathematical calculations ya matrix operation nahi ho sakte.
    # Isliye hum un bytes ko 0-255 wale unsigned integer (uint8) 1D array mein cast karte hain.
    nparr = np.frombuffer(contents, np.uint8)
    
    # STEP 3: DECOMPRESSION & IMAGE DECODING (The OpenCV Engine)
    # KAB: Jab data numeric array mein badal chuka ho.
    # KYUN: Image headers (PNG/JPG compression) ko unpack karke actual 3D pixel grid matrix banana.
    # IMREAD_COLOR model ko batata hai ke data ko standard BGR formats mein decode kare.
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # STEP 4: MATRIX MATRIX DIMENSION ANALYSIS
    # KYUN: YOLOv8 ya Kisi bhi CV model ko frame bhejne se pehle check karna ke dimensions kya hain.
    # OpenCV image array ka structural format hamesha (Height, Width, Channels) hota hai.
    height, width, channels = img.shape
    
    # STEP 5: METADATA RESPONSE GENERATION
    # KYUN: Client (Frontend) ko verify karwana ke data bilkul successfully compute ho gaya hai.
    return {
        "status": "Image Successfully Received & Ingested! 🎯",
        "file_metadata": {
            "original_name": file.filename,
            "content_type": file.content_type,
            "file_size_bytes": len(contents)
        },
        "opencv_matrix_properties": {
            "pixel_width": width,
            "pixel_height": height,
            "color_channels": channels,
            "matrix_type": str(img.dtype)
        }
    }