from fastapi import APIRouter

router = APIRouter(prefix="/crawler", tags=["Website Scraper Sync"])

@router.post("/trigger")
async def trigger_crawl_job():
    """Trigger site crawl for RAG vectorization."""
    return {"message": "Crawl job triggered"}
