from fastapi import APIRouter
from app.services.runtime_status import get_runtime_status

router = APIRouter(
    prefix="/system",
    tags=["System"]
)


@router.get("/status")
def system_status():
    return get_runtime_status()
