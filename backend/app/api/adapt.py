from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.platform_content import AdaptRequest, PlatformContentResponse
from app.services.adapt_service import adapt_content,adapt_content_with_ai


router = APIRouter(prefix="/api/adapt", tags=["平台适配"])


@router.post("", response_model=List[PlatformContentResponse], summary="生成多平台适配内容")
def adapt_content_api(request: AdaptRequest, db: Session = Depends(get_db)):
    return adapt_content(
        db=db,
        content_id=request.content_id,
        platforms=request.platforms
    )

@router.post("/ai", response_model=List[PlatformContentResponse], summary="AI 生成多平台适配内容")
def adapt_content_ai_api(request: AdaptRequest, db: Session = Depends(get_db)):
    return adapt_content_with_ai(
        db=db,
        content_id=request.content_id,
        platforms=request.platforms
    )

# sk-62ffaae486d844aead231d93fd6e954d