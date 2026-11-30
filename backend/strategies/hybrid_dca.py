# -*- coding: utf-8 -*-
"""
HybridDcaStrategy
=================
Akilli DCA (varsayilan: LONG only).

Mantik:
  EMA(N) trend filtresi + RSI(14) asiri satim
  LONG  : RSI(14) < rsi_buy_threshold  VE  fiyat > EMA(ema_period)
  SHORT : (opsiyonel) RSI(14) > rsi_sell_threshold  VE  fiyat < EMA(ema_period)

Cikis: position_manager (TP / Trailing / Partial TP)
DCA : Klasik (initial_price bazli, config 'steps')
"""

import numpy as np
from .base import BaseStrategy


def _calc_rsi(closes, period=14):
    if len(closes) <= period:
        return [None] * len(closes)
    arr = np.array(closes, dtype=float)
    deltas = np.diff(arr)
    gains = np.where(deltas > 0, deltas, 0.0)
    losses = np.where(deltas < 0, -deltas, 0.0)
    avg_gain = float(np.mean(gains[:period]))
    avg_loss = float(np.mean(losses[:period]))
    rsi_values = [None] * period
    if avg_loss == 0:
        rsi_values.append(100.0)
    else:
        rs = avg_gain / avg_loss
        rsi_values.append(100 - (100 / (1 + rs)))
    for i in range(period, len(deltas)):
        avg_gain = (avg_gain * (period - 1) + gains[i]) / period
        avg_loss = (avg_loss * (period - 1) + losses[i]) / period
        if avg_loss == 0:
            rsi_values.append(100.0)
        else:
            rs = avg_gain / avg_loss
            rsi_values.append(100 - (100 / (1 + rs)))
    return rsi_values


def _calc_ema(prices, period):
    if not prices or len(prices) < period:
        return [None] * len(prices)
    arr = np.array(prices, dtype=float)
    ema = [None] * (period - 1)
    first_sma = float(np.mean(arr[:period]))
    ema.append(first_sma)
    multiplier = 2.0 / (period + 1)
    prev = first_sma
    for i in range(period, len(arr)):
        curr = (arr[i] - prev) * multiplier + prev
        ema.append(curr)
        prev = curr
    return ema


class HybridDcaStrategy(BaseStrategy):
    name = "HYBRID_DCA"

    def evaluate(self, candles, current_position=None, **kwargs):
        ema_period = int(self.params.get("emaPeriod", 200))
        rsi_period = int(self.params.get("rsiPeriod", 14))
        rsi_buy    = float(self.params.get("rsiBuyThreshold", 30))
        rsi_sell   = float(self.params.get("rsiSellThreshold", 70))
        long_enabled  = bool(self.params.get("longTrade", True))
        short_enabled = bool(self.params.get("shortTrade", False))

        need = max(ema_period, rsi_period) + 5
        if not candles or len(candles) < need:
            return {"signal": None, "reason": f"Yetersiz veri ({len(candles)}/{need})",
                    "meta": {"ema": None, "rsi": None}}

        closed = candles[:-1]
        closes = [c["close"] for c in closed]

        ema = _calc_ema(closes, ema_period)
        rsi = _calc_rsi(closes, rsi_period)
        current_ema = ema[-1] if ema else None
        current_rsi = rsi[-1] if rsi else None

        if current_ema is None or current_rsi is None:
            return {"signal": None, "reason": "Hesaplama basarisiz",
                    "meta": {"ema": None, "rsi": None}}

        price = candles[-1]["close"]
        ctime = candles[-1]["time"]

        if current_position:
            return {"signal": None,
                    "reason": f"Pozisyon acik, EMA={current_ema:.4f} RSI={current_rsi:.1f}",
                    "meta": {"ema": current_ema, "rsi": current_rsi, "candle_time": ctime}}

        dev = (price - current_ema) / current_ema * 100 if current_ema else 0

        long_cond  = (current_rsi < rsi_buy)  and (price > current_ema) and long_enabled
        short_cond = (current_rsi > rsi_sell) and (price < current_ema) and short_enabled

        if long_cond:
            return {"signal": "LONG",
                    "reason": f"RSI={current_rsi:.1f}<{rsi_buy} VE fiyat>EMA (dev={dev:+.2f}%)",
                    "entry_price": price,
                    "meta": {"ema": current_ema, "rsi": current_rsi,
                             "candle_time": ctime, "deviation_pct": dev}}

        if short_cond:
            return {"signal": "SHORT",
                    "reason": f"RSI={current_rsi:.1f}>{rsi_sell} VE fiyat<EMA (dev={dev:+.2f}%)",
                    "entry_price": price,
                    "meta": {"ema": current_ema, "rsi": current_rsi,
                             "candle_time": ctime, "deviation_pct": dev}}

        return {"signal": None,
                "reason": f"EMA={current_ema:.4f} ({dev:+.2f}%) RSI={current_rsi:.1f}",
                "meta": {"ema": current_ema, "rsi": current_rsi, "deviation_pct": dev}}
