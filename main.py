from fastapi import FastAPI, UploadFile, File
import shutil
import os

from extractor import extract_text_from_pdf, extract_fields
from router import check_missing_fields, determine_route

app = FastAPI()


UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/process-claim")
async def process_claim(file: UploadFile = File(...)):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    extracted_data = extract_fields(text)

    if "error" in extracted_data:
        return extracted_data

    missing_fields = check_missing_fields(extracted_data)

    route, reason = determine_route(
        extracted_data,
        missing_fields
    )

    result = {
        "extractedFields": extracted_data,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reason
    }

    return result