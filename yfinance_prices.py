import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def get_current_price(ticker: str) -> dict:
    t = yf.Ticker(ticker)
    info = t.fast_info
    return {
        "ticker": ticker.upper(),
        "price": info.last_price,
        "currency": info.currency,
        "market_cap": getattr(info, "market_cap", None),
    }


def get_historical_prices(
    ticker: str,
    period: str = "1mo",
    interval: str = "1d",
) -> pd.DataFrame:
    """
    period: 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
    interval: 1m, 2m, 5m, 15m, 30m, 60m, 90m, 1h, 1d, 5d, 1wk, 1mo, 3mo
    """
    df = yf.download(ticker, period=period, interval=interval, progress=False)
    df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
    return df


def get_multiple_prices(tickers: list[str]) -> pd.DataFrame:
    data = yf.download(tickers, period="1d", progress=False)["Close"]
    return data


if __name__ == "__main__":
    tickers = ["AAPL", "MSFT", "BTC-USD"]

    print("=== Prezzi correnti ===")
    for ticker in tickers:
        info = get_current_price(ticker)
        print(f"{info['ticker']}: {info['price']:.2f} {info['currency']}")

    print("\n=== Storico AAPL (1 mese, giornaliero) ===")
    df = get_historical_prices("AAPL", period="1mo", interval="1d")
    print(df[["Open", "High", "Low", "Close", "Volume"]].tail(5).to_string())

    print("\n=== Chiusure multiple (oggi) ===")
    closes = get_multiple_prices(tickers)
    print(closes.to_string())
