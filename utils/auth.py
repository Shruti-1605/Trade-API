from fastapi import Header, HTTPException, Query
from typing import Optional

API_KEY = "12345"

def verify_api_key(
    x_api_key: Optional[str] = Header(None),
    key: Optional[str] = Query(None)
):
    provided_key = x_api_key or key
    if provided_key != API_KEY:
        raise HTTPException(
            status_code=401, 
            detail="Unauthorized. Provide 'X-API-Key' in headers OR '?key=12345' in URL."
        )
    return provided_key