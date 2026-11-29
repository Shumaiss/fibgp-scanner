"""
us_fetch.py — OHLCV from the free Yahoo chart API for US shares, and for the
Forex market's FX pairs, commodities and indices (fetch_yahoo).

Daily / weekly / monthly come straight from the API. 4H is built from 1-hour
bars: US shares split per trading session the way TradingView does
(09:30-13:30 and 13:30-16:00 New York time); round-the-clock markets use
fixed 4-hour UTC blocks (00:00, 04:00, ...).

Returns Date-indexed Open/High/Low/Close/Volume floats, or None on failure
with the reason in LAST_ERRORS. Results are kept in memory for 15 minutes.
"""

from __future__ import annotations

import threading
import time
from datetime import date, datetime, timezone

import pandas as pd
import requests

HOSTS = ("https://query1.finance.yahoo.com", "https://query2.finance.yahoo.com")
LAST_ERRORS: dict[str, str] = {}
_TTL = 15 * 60
_cache: dict = {}
_lock = threading.Lock()
_last_call = [0.0]
_fails = [0, 0.0]          # consecutive transport failures, cool-off until
_tls = threading.local()


def _session() -> requests.Session:
    s = getattr(_tls, "s", None)
    if s is None:
        s = requests.Session()
        s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                        "AppleWebKit/537.36 (KHTML, like Gecko) "
                                        "Chrome/124.0 Safari/537.36",
                          "Accept": "application/json"})
        _tls.s = s
    return s


def _pace():
    with _lock:
        wait = 0.12 - (time.time() - _last_call[0])
        if wait > 0:
            time.sleep(wait)
        _last_call[0] = time.time()


def yahoo_symbol(sym: str) -> str:
    return sym.replace(".", "-")          # BRK.B -> BRK-B


def _get(sym: str, params: dict, ticker: str | None = None):
    """One chart request. Returns (result_dict | None, error | None, transport_fail)."""
    err, transport = None, False
    for attempt, host in enumerate(HOSTS * 2):
        if attempt:
            time.sleep(0.6 * attempt)
        _pace()
        try:
            r = _session().get(f"{host}/v8/finance/chart/{ticker or yahoo_symbol(sym)}",
                               params=params, timeout=20)
        except requests.RequestException as e:
            err, transport = f"YH {type(e).__name__}", True
            continue
        if r.status_code == 429 or r.status_code >= 500:
            err, transport = f"YH HTTP {r.status_code}", True
            continue
        try:
            chart = (r.json() or {}).get("chart") or {}
        except ValueError:
            err, transport = "YH bad JSON", True
            continue
        res = (chart.get("result") or [None])[0]
        if not res:
            desc = (chart.get("error") or {}).get("description") or f"HTTP {r.status_code}"
            return None, f"YH not listed: {str(desc)[:60]}", False
        return res, None, False
    return None, err or "YH unknown failure", transport


def _frame(res: dict, intraday: bool, local: bool = True) -> pd.DataFrame | None:
    ts = res.get("timestamp") or []
    q = ((res.get("indicators") or {}).get("quote") or [{}])[0]
    if not ts or not q:
        return None
    off = int((res.get("meta") or {}).get("gmtoffset") or 0) if (local or not intraday) else 0
    idx = [datetime.fromtimestamp(t + off, tz=timezone.utc).replace(tzinfo=None) for t in ts]
    idx = pd.DatetimeIndex(idx) if intraday else pd.DatetimeIndex(idx).normalize()
    df = pd.DataFrame({"Open": q.get("open"), "High": q.get("high"),
                       "Low": q.get("low"), "Close": q.get("close"),
                       "Volume": q.get("volume")}, index=idx).astype(float)
    df = df.dropna(subset=["Open", "High", "Low", "Close"])
    df["Volume"] = df["Volume"].fillna(0.0)
    return df[~df.index.duplicated(keep="last")].sort_index()


def _to_4h(h: pd.DataFrame) -> pd.DataFrame:
    """1-hour bars (New York local time) -> two session bars per day:
    09:30-13:30 and 13:30-16:00."""
    mins = h.index.hour * 60 + h.index.minute
    h = h[(mins >= 570) & (mins < 960)]
    mins = h.index.hour * 60 + h.index.minute
    start = h.index.normalize() + pd.to_timedelta(
        [570 if m < 810 else 810 for m in mins], unit="m")
    g = h.groupby(start)
    return pd.DataFrame({"Open": g["Open"].first(), "High": g["High"].max(),
                         "Low": g["Low"].min(), "Close": g["Close"].last(),
                         "Volume": g["Volume"].sum()}).sort_index()


def _to_4h_utc(h: pd.DataFrame) -> pd.DataFrame:
    """1-hour bars (UTC) -> fixed 4-hour blocks for round-the-clock markets."""
    g = h.groupby(h.index.floor("4h"))
    return pd.DataFrame({"Open": g["Open"].first(), "High": g["High"].max(),
                         "Low": g["Low"].min(), "Close": g["Close"].last(),
                         "Volume": g["Volume"].sum()}).sort_index()


def fetch_us(sym: str, start: date, tf: str = "1d") -> pd.DataFrame | None:
    return fetch_yahoo(sym, start, tf)


def fetch_yahoo(sym: str, start: date, tf: str = "1d", ticker: str | None = None,
                us_session: bool = True) -> pd.DataFrame | None:
    """sym is the name shown in the app; ticker is Yahoo's symbol when it
    differs (EURUSD -> EURUSD=X, XAU -> GC=F). us_session=False builds 4H
    from fixed UTC blocks instead of US stock-market sessions."""
    key = (sym, tf, start.isoformat())
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < _TTL:
        return hit[1]
    if _fails[1] > time.time():
        LAST_ERRORS[sym] = "YH cooling down (too many errors from data source)"
        return None
    p1 = int(datetime(start.year, start.month, start.day, tzinfo=timezone.utc).timestamp())
    if tf == "4h":
        # the API serves 1-hour bars for the last ~730 days only
        p1 = max(p1, int(time.time()) - 720 * 86400)
    interval = {"1w": "1wk", "1mo": "1mo", "4h": "60m"}.get(tf, "1d")
    params = {"period1": p1, "period2": int(time.time()) + 86400,
              "interval": interval, "includePrePost": "false",
              "includeAdjustedClose": "false"}
    res, err, transport = _get(sym, params, ticker)
    if res is None:
        LAST_ERRORS[sym] = err
        if transport:
            _fails[0] += 1
            if _fails[0] >= 8:
                _fails[0], _fails[1] = 0, time.time() + 120
        return None
    _fails[0] = 0
    df = _frame(res, intraday=(tf == "4h"), local=us_session)
    if df is None or df.empty:
        LAST_ERRORS[sym] = "YH no rows returned"
        return None
    if tf == "4h":
        df = _to_4h(df) if us_session else _to_4h_utc(df)
    LAST_ERRORS.pop(sym, None)
    _cache[key] = (time.time(), df)
    return df
