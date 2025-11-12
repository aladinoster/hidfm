"""Data routes."""

from fastapi import APIRouter
import httpx

router = APIRouter()

BASE_URL = "https://data.iledefrance.fr/api/explore/v2.1/catalog/datasets/services-disponibles-bureaux-de-poste-agences-postales-relais-poste/records"

@router.get("/data/status")
async def data_status():
    """Get data service status."""
    return {"status": "ready", "service": "Data Processing"}

@router.get("/data/full")
async def fetch_full_data():
    """
    Fetch the full dataset from the external API and add a column for batch numbers.

    Returns:
        List of records with an additional batch column.
    """
    limit = 100
    offset = 0
    all_records = []
    batch_number = 1

    async with httpx.AsyncClient() as client:
        while True:
            response = await client.get(BASE_URL, params={"limit": limit, "offset": offset})
            response.raise_for_status()
            data = response.json()

            records = data.get("records", [])
            if not records:
                break

            # Add batch number to each record
            for record in records:
                record["batch_number"] = batch_number

            all_records.extend(records)

            offset += limit
            batch_number += 1

    return all_records
