from fastapi import APIRouter, HTTPException, status, Query
from app.schemas.plans import PlanCreate, PlanRead, PlanUpdate
from app.storage import plans, plan_id_counter
from typing import Annotated
from app.dependencies.plans import PlanDep

router = APIRouter(prefix="/plans", tags=["Plans"])

@router.get("/{plan_id}", response_model=PlanRead)
def read_plan(plan: PlanDep):
    return plan


@router.get("", response_model=list[PlanRead])
def read_plans(
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
    is_active: bool | None = None
):
    items = list(plans.values())
    
    if is_active is not None:
        items = [
            plan for plan in items
            if plan["is_active"] == is_active
        ]
    
    return items[offset:offset + limit]

@router.post("", response_model=PlanRead, status_code=status.HTTP_201_CREATED)
def create_plan(payload: PlanCreate):
    for plan in plans.values():
        if plan["name"] == payload.name:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Тариф с таким названием уже существует"
            )
    plan_id = next(plan_id_counter)
    data = payload.model_dump()
    data["id"] = plan_id
    plans[plan_id] = data

    return data

@router.patch("/{plan_id}", response_model=PlanRead)
def update_plan(
    plan: PlanDep,
    payload: PlanUpdate
):
    changes = payload.model_dump(exclude_unset=True)

    for key, value in changes.items():
        if key != "description" and value is None:
            raise HTTPException(
                status_code=422,
                detail=f"Поле {key} не может быть null"
            )

    if "name" in changes:
        for existing_plan in plans.values():
            if (
                existing_plan["id"] != plan["id"]
                and existing_plan["name"] == changes["name"]
            ):
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Тариф с таким названием уже существует"
                )

    plan.update(changes)

    return plan

@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_plan(plan: PlanDep):
    plans.pop(plan["id"])