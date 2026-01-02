# Token Insight & Analytics API

Backend service for crypto analytics, featuring AI-powered token insights and HyperLiquid PnL tracking.

## Setup Instructions

### 1. Local Development
2. **Environment:** create conda/pyvirtual env(example for creating conda env: conda create --name "backend_assignment_env" python=3.10).
3. **Activate:** `conda activate backend_assignment_env`
4. **Env Vars:** Rename `.env.example` to `.env` and add your OpenAI Key.
5. **Run:** `uvicorn app.main:app --reload`

### 2. Endpoints
- **POST** `/api/token/:id/insight`: AI analysis of a token.
- **GET** `/api/hyperliquid/:wallet/pnl`: Daily PnL tracking.
