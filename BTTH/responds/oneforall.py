from pydantic import BaseModel, Field
from typing import TypeVar, Generic, Any
from datetime import datetime, timezone
T = TypeVar("T")

class StandarRespond(BaseModel, Generic[T]):
    status_code: int 
    message: str
    error: list[dict[str, Any]] | str | None = None
    data: T | None 
    request: str 
    timestamp: datetime = Field(default_factory=(lambda:datetime.now(timezone.utc)))

class SuccessfulRespond(StandarRespond[T], Generic[T]):
    error:Any = None

class FailRespond(StandarRespond[None]):
    data: None = None