from fastapi import FastAPI, HTTPException
from app.models import InsightRequest, InsightResponse, PnLResponse
from app.services import get_coingecko_data, generate_token_insight, get_hyperliquid_pnl
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Token Insight & Analytics API")

@app.get("/")
def health_check():
    return {"status": "running", "docs_url": "/docs"}

@app.post("/api/token/{token_id}/insight", response_model=InsightResponse)
async def get_token_insight(token_id: str, request: InsightRequest = None):
    # Default values if body is missing
    currency = request.vs_currency if request else "usd"
    days = request.history_days if request else 30

    # 1. Fetch Data
    token_data = await get_coingecko_data(token_id, currency, days)
    if not token_data:
        raise HTTPException(status_code=404, detail="Token not found on CoinGecko")

    # 2. Call AI
    ai_insight = await generate_token_insight(token_data)

    # 3. Construct Response
    return {
        "source": "coingecko",
        "token": {
            "id": token_data["id"],
            "symbol": token_data["symbol"],
            "name": token_data["name"],
            "market_data": token_data["market_data"]
        },
        "insight": ai_insight,
        "model": {"provider": "openai", "model": os.getenv("AI_MODEL", "gpt-4o-mini")}
    }

# HyperLiquid PnL API
@app.get("/api/hyperliquid/{wallet}/pnl", response_model=PnLResponse)
async def get_pnl(wallet: str, start: str, end: str):
    if len(wallet) < 10:
        raise HTTPException(status_code=400, detail="Invalid wallet address")

    try:
        data = await get_hyperliquid_pnl(wallet, start, end)
        
        return {
            "wallet": wallet,
            "start": start,
            "end": end,
            "daily": data["daily"],
            "summary": data["summary"],
            "diagnostics": {
                "data_source": "hyperliquid_api",
                "note": "PnL calculated using daily close prices"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
