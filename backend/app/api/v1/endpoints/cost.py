from fastapi import APIRouter
from app.modules.cost.schemas import DashboardCostResponse
from app.modules.cost.service import fetch_dashboard_cost

router = APIRouter()

# 대시보드 비용 API : 시간당/일누적 비용 조회 후 반환
@router.get("/dashboard", response_model=DashboardCostResponse)
async def get_dashboard_cost():
    return await fetch_dashboard_cost()