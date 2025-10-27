
import yfinance as yf
import os

def get_stock_data(ticker: str) -> dict:
    """
    Fetch key financials using yfinance (free).
    Returns structured dict with revenue, EBITDA, price, etc.
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        financials = stock.financials  
        balance_sheet = stock.balance_sheet
        cashflow = stock.cashflow

        
        latest_income = financials.iloc[:, 0] if not financials.empty else {}
        latest_balance = balance_sheet.iloc[:, 0] if not balance_sheet.empty else {}
        latest_cashflow = cashflow.iloc[:, 0] if not cashflow.empty else {}

        return {
            "ticker": ticker,
            "company_name": info.get("longName", ticker),
            "price": info.get("currentPrice"),
            "market_cap": info.get("marketCap"),
            "revenue": latest_income.get("Total Revenue"),
            "ebitda": latest_income.get("EBITDA"),
            "net_income": latest_income.get("Net Income"),
            "total_debt": latest_balance.get("Total Debt"),
            "cash": latest_balance.get("Cash And Cash Equivalents"),
            "operating_cash_flow": latest_cashflow.get("Operating Cash Flow"),
            "shares_outstanding": info.get("sharesOutstanding")
        }
    except Exception as e:
        return {"ticker": ticker, "error": f"Failed to fetch data: {str(e)}"}