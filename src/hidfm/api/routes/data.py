"""Data routes."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/data/status")
async def data_status():
    """Get data service status."""
    return {"status": "ready", "service": "Data Processing"}
