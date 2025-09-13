from fastapi import FastAPI
from app.controllers import sample_controller

app = FastAPI(title="My Windows Skeleton API")

# Register routes
app.include_router(sample_controller.router, prefix="/sample", tags=["Sample"])
