"""Core scoring helpers. Paper-trading / research only; no live orders."""
from __future__ import annotations

MASTERS = ['沃伦·巴菲特', '本杰明·格雷厄姆', '查理·芒格', '塞思·卡拉曼', '霍华德·马克斯', '乔尔·格林布拉特', '约翰·邓普顿', '沃尔特·施洛斯', '莫尼什·帕伯莱', '比尔·阿克曼']
UNIVERSE = ['AAPL', 'MSFT', 'BRK.B', 'GOOGL', 'AMZN', 'META', 'NVDA', 'JPM', 'V', 'MA']
RULES = ['高 ROE 与稳定自由现金流', '低负债', '宽护城河', '价格低于内在价值时才买入', '长期持有，少交易']


def moving_average(values: list[float], window: int) -> float:
    if window <= 0:
        raise ValueError("window must be positive")
    sample = values[-window:]
    return sum(sample) / len(sample)


def momentum(values: list[float], lookback: int = 20) -> float:
    if len(values) <= lookback or values[-lookback - 1] == 0:
        return 0.0
    return values[-1] / values[-lookback - 1] - 1.0


def value_score(**kwargs: float) -> float:
    """Return a simple 0-100 research score from named factors.

    Unknown factors are ignored so beginners can add data gradually.
    Positive factors raise the score; risk factors lower it.
    """
    positive = ["roe", "fcf_yield", "moat", "growth", "trend", "carry", "liquidity"]
    negative = ["debt", "peg", "volatility", "drawdown"]
    score = 50.0
    for key in positive:
        score += float(kwargs.get(key, 0.0))
    for key in negative:
        score -= float(kwargs.get(key, 0.0))
    return max(0.0, min(100.0, score))


def position_size(capital: float, risk_pct: float, stop_distance_pct: float) -> float:
    """Risk-based position size. Example: risk 1% with a 5% stop."""
    if capital <= 0 or risk_pct <= 0 or stop_distance_pct <= 0:
        return 0.0
    return capital * risk_pct / stop_distance_pct
