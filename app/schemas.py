from pydantic import BaseModel
from datetime import datetime

class TickerDataBase(BaseModel):
    datetime: datetime
    open: float
    high: float
    low: float
    close: float
    volume: int

class TickerDataCreate(TickerDataBase):
    pass

class TickerDataResponse(TickerDataBase):
    id: int

    class Config:
        from_attributes = True
