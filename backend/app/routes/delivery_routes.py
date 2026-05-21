from fastapi import APIRouter

router = APIRouter(prefix="/deliveries", tags=["Deliveries"])

@router.get("/")
def list_deliveries():
    return []
