from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from typing import Any
import httpx

# OpenCost API 기본주소
OPENCOST_URL = "http://localhost:9003"


# 마지막으로 조회성공한 데이터 저장 → OpenCost 조회 실패시 이 값을 반환 (이전값)
_last_success = {
    "estimated_hourly_cost": 0.0,
    "cumulative_daily_cost": 0.0,
    "currency": "USD",
    "source": "default",
    "updated_at": None,
}


# OpenCost 비용 데이터 조회 → 대시보드 비용 정보 반환 함수
async def fetch_dashboard_cost() -> dict[str, Any]:
    global _last_success

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            
            # 최근 1시간 비용 조회
            hourly_resp = await client.get(
                f"{OPENCOST_URL}/allocation",
                params={"window": "1h"},
            )
            hourly_resp.raise_for_status()      # HTTP 오류 발생시 예외 발생
            hourly_data = hourly_resp.json()    # JSON 응답 파싱

            # 하루 누적 비용 조회
            daily_resp = await client.get(
                f"{OPENCOST_URL}/allocation",
                params={"window": "1d"},
            )
            daily_resp.raise_for_status()
            daily_data = daily_resp.json()

        # allocation 응답에서 totalCost 합산
        estimated_hourly_cost = round(extract_total_cost(hourly_data), 6)
        cumulative_daily_cost = round(extract_total_cost(daily_data), 6)

        # 정상적으로 조회 성공 → 결과 생성
        result = {
            "estimated_hourly_cost": estimated_hourly_cost,
            "cumulative_daily_cost": cumulative_daily_cost,
            "currency": "USD",
            "source": "live",
            "updated_at": datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M:%S"),
        }

        # 캐시 갱신
        _last_success = result
        return result

    # OpenCost 호출 실패시 fallback 처리
    except Exception:
        # 이전 조회 성공 데이터가 존재하는 경우 → 캐시 데이터 반환
        if _last_success["updated_at"] is not None:
            cached = dict(_last_success)
            cached["source"] = "cached"  # 캐시 데이터임을 표시
            return cached

        # 이전 데이터 없는 경우 → 기본값 반환
        return {
            "estimated_hourly_cost": 0.0,
            "cumulative_daily_cost": 0.0,
            "currency": "USD",
            "source": "default",
            "updated_at": None,
        }

# 모든 workload의 totalCost 합산 함수
def extract_total_cost(data: dict[str, Any]) -> float:
    if not isinstance(data, dict):
        return 0.0

    # data가 리스트 형태가 아닌 경우 → 잘못된 응답
    allocation_list = data.get("data")
    if not isinstance(allocation_list, list) or not allocation_list:
        return 0.0

    allocation_map = allocation_list[0]
    if not isinstance(allocation_map, dict):
        return 0.0

    total = 0.0

    # 각 Pod/Container allocation 순회
    for item in allocation_map.values():
        if not isinstance(item, dict):
            continue

        try:
            total += float(item.get("totalCost", 0.0))  # totalCost → float 변환 후 합산
        except (TypeError, ValueError):
            continue

    return total