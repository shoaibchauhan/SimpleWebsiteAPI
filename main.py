# main.py

import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "SimpleWebsiteAPI.settings")
django.setup()

from fastapi import FastAPI
from myapp.router import router  # ✅ Correct import

app = FastAPI()
app.include_router(router)  # ✅ Include router

@app.get("/")
def root():
    return {
        "message": "Hello! Use this link for Swagger UI",
        "swagger_url": "http://127.0.0.1:8000/docs"
    }
