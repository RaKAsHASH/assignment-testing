from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class InsightRequest(BaseModel):
    vs_currency: str = "usd"
    history_days: int = 30

class TokenData(BaseModel):
    id: str
    symbol: str
    name: str
    market_data: Dict[str, Any]

class InsightResponse(BaseModel):
    source: str
    token: TokenData
    insight: Dict[str, Any]
    model: Dict[str, str]

class DailyPnL(BaseModel):
    date: str
    realized_pnl_usd: float
    unrealized_pnl_usd: float
    fees_usd: float
    funding_usd: float
    net_pnl_usd: float
    equity_usd: float

class PnLSummary(BaseModel):
    total_realized_usd: float
    total_unrealized_usd: float
    total_fees_usd: float
    total_funding_usd: float
    net_pnl_usd: float

class PnLResponse(BaseModel):
    wallet: str
    start: str
    end: str
    daily: List[DailyPnL]
    summary: PnLSummary
    diagnostics: Dict[str, Any]
