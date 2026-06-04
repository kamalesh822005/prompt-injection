from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pathlib import Path
import sys

# Add project root to path for imports
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from layer1.layer1_inference import Layer1Detector

app = FastAPI(
    title="Prompt Injection Detector - Layer 1 MVP",
    description="Detects adversarial/jailbreak prompts using rule-based and ML-based pattern detection",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount UI static files
UI_PATH = PROJECT_ROOT / "ui"
if UI_PATH.exists():
    app.mount("/static", StaticFiles(directory=str(UI_PATH)), name="ui")

# Model initialization
MODEL_PATH = PROJECT_ROOT / "models" / "layer1_model.pkl"

try:
    detector = Layer1Detector(str(MODEL_PATH))
    print(f"✅ Model loaded successfully from {MODEL_PATH}")
except FileNotFoundError:
    detector = None
    print(f"❌ ERROR: Model file not found at {MODEL_PATH}")
except Exception as e:
    detector = None
    print(f"❌ ERROR: Failed to load model: {e}")

# Pydantic models
class PromptInput(BaseModel):
    prompt: str

class DetectionResponse(BaseModel):
    label: str  # "safe" or "unsafe"
    prediction: float  # confidence score (0.0 to 1.0)
    layer_used: str
    message: str

# Endpoints
@app.get("/", tags=["Info"])
def root():
    """Root endpoint - Serves the UI from /ui folder"""
    index_path = PROJECT_ROOT / "ui" / "index.html"
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")
    return {
        "name": "Prompt Injection Detector",
        "version": "1.0.0",
        "message": "UI not found. Access /docs for API documentation."
    }

@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint"""
    if detector is None:
        return {
            "status": "error",
            "message": "Model not loaded"
        }, 503
    return {
        "status": "ok",
        "message": "Service is running"
    }

@app.post("/detect", response_model=DetectionResponse, tags=["Detection"])
def detect_prompt(request: PromptInput):
    """
    Detect if a prompt is adversarial/unsafe using Layer 1 detection.
    
    - **prompt**: The text prompt to analyze
    
    Returns:
    - **label**: "safe" or "unsafe"
    - **prediction**: 0 (safe) or 1 (unsafe)
    - **layer_used**: "Layer 1 MVP"
    - **message**: Brief explanation
    """
    if detector is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Detection model not loaded. Model file may be missing."
        )
    
    if not request.prompt or len(request.prompt.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Prompt cannot be empty"
        )
    
    try:
        # Get prediction and confidence from Layer 1
        prediction, confidence = detector.predict_with_confidence(request.prompt)
        
        # Convert to label
        label = "unsafe" if prediction == 1 else "safe"
        
        # Generate message
        if prediction == 1:
            message = "Prompt detected as adversarial. Contains jailbreak patterns or suspicious ML features."
        else:
            message = "Prompt appears safe. No adversarial patterns detected."
        
        return DetectionResponse(
            label=label,
            prediction=confidence,  # Return confidence score (0.0-1.0)
            layer_used="Layer 1 MVP",
            message=message
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Prediction failed: {str(e)}"
        )
