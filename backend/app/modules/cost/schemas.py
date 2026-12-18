from typing import Optional
from pydantic import BaseModel

class DashboardCostResponse(BaseModel):
    estimated_hourly_cost: float        # 시간당 비용
    cumulative_daily_cost: float        # 일 누적 비용
    currency: str = "USD"               # 기본 통화(USD)
    source: str                         # 조회 성공 / 이전값 / 기본값 구분
    updated_at: Optional[str] = None    # 업데이트 시각