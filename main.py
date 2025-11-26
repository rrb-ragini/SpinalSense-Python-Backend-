from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from scoliolyzer.analyze.analyze import analyze_single_image
import shutil
import uuid
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/cobb-angle")
async def cobb_angle(file: UploadFile = File(...)):
    try:
        # Save uploaded image
        filename = f"/tmp/{uuid.uuid4()}.png"
        with open(filename, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Run analysis
        result = analyze_single_image(filename)

        return {
            "cobb_angle": float(result["cobb_angle"]),
            "upper_endplate": result["upper_endplate"],
            "lower_endplate": result["lower_endplate"],
            "rotation": result.get("rotation", None)
        }

    except Exception as e:
        return {"error": str(e)}
