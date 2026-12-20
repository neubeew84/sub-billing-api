from pydantic import BaseModel, Field

class PlanCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    description: str | None = None
    price: int = Field(gt=0)
    duration_days: int = Field(gt=0, le=365)
    is_active: bool = True

class PlanUpdate(BaseModel):
    name: str | None = Field(default= None, min_length=3, max_length=50)
    description: str | None = None
    price: int | None = Field(default= None, gt=0)
    duration_days: int | None = Field(default= None, gt=0, le=365)
    is_active: bool | None = None

class PlanRead(PlanCreate):
    id: int