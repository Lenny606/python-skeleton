from fastapi import APIRouter
from app.views.sample_view import SampleResponse

router = APIRouter()

@router.get("/", response_model=SampleResponse)
def read_sample():
    return {"message": "Hello from Windows project!"}
