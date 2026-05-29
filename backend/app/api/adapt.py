from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.platform_content import AdaptRequest, PlatformContentResponse
from app.services.adapt_service import adapt_content


router = APIRouter(prefix="/api/adapt", tags=["平台适配"])


@router.post("", response_model=List[PlatformContentResponse], summary="生成多平台适配内容")
def adapt_content_api(request: AdaptRequest, db: Session = Depends(get_db)):
    return adapt_content(
        db=db,
        content_id=request.content_id,
        platforms=request.platforms
    )