from typing import Annotated, Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from docops.core.config import Settings, get_settings

router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    status: Literal["ok"]
    app_name: str
    environment: str


@router.get("/health", response_model=HealthResponse, status_code=200)
def health_check(settings: Annotated[Settings, Depends(get_settings)]) -> HealthResponse:
    return HealthResponse(status="ok", app_name=settings.app_name, environment=settings.environment)
