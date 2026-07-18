from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

# Create FastAPI application
app = FastAPI()

# ----------------------------------------------------
# STEP 1: Create a folder to store uploaded files
# ----------------------------------------------------
# If the folder doesn't exist, create it.
# This is where uploaded files will be saved.

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ----------------------------------------------------
# STEP 2: Serve uploaded files
# ----------------------------------------------------
# This tells FastAPI:
#
# URL                Actual Folder
# /files/image.png -> uploads/image.png
#
# So if a user opens:
#
# http://127.0.0.1:8000/files/photo.jpg
#
# FastAPI automatically returns:
#
# uploads/photo.jpg
#
# No custom API is required.

app.mount(
    "/files",
    StaticFiles(directory=UPLOAD_DIR),
    name="files"
)


# ----------------------------------------------------
# Home Route
# ----------------------------------------------------
@app.get("/")
def home():
    return {
        "message": "File Upload API Running"
    }


# ----------------------------------------------------
# STEP 3: Upload API
# ----------------------------------------------------
# UploadFile receives the uploaded file.
#
# File(...) means this parameter is required.
#
# The browser sends multipart/form-data.
#
# FastAPI converts that request into an UploadFile object.

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # Example:
    #
    # file.filename
    #
    # resume.pdf

    filename = file.filename

    # Validate filename

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected"
        )

    # Create complete path
    #
    # uploads + resume.pdf
    #
    # becomes
    #
    # uploads/resume.pdf

    file_path = os.path.join(
        UPLOAD_DIR,
        filename
    )

    # Save file permanently
    #
    # "wb" means Write Binary.
    #
    # Binary mode is used because
    # images, pdfs, videos etc.
    # are binary files.

    with open(file_path, "wb") as buffer:

        # Copy uploaded file
        #
        # Source:
        # file.file
        #
        # Destination:
        # uploads/resume.pdf

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # Return response

    return {

        "message": "File Uploaded Successfully",

        "filename": filename,

        "file_url":
        f"http://127.0.0.1:8000/files/{filename}"
    }

