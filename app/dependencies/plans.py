from typing import Annotated
from fastapi import HTTPException, Path, status, Depends
from app.storage import plans

def get_plan_or_404(
        plan_id: Annotated[int, Path(gt=0)]
) -> dict:
    plan = plans.get(plan_id)

    if plan is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Тариф не найден"
        )

    return plan

PlanDep = Annotated[dict, Depends(get_plan_or_404)]