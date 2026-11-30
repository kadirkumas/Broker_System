# -*- coding: utf-8 -*-
"""
HATrendStrategy
===============
Heikin Ashi (HA) bazli trend stratejisi (Hibrit Model).

Mantik:
  - Sinyal (Giris): Heikin Ashi mumlarina gore uretilir.
    * LONG:  Ardiskik 2 YESIL HA mumu VE fiyat > EMA(200)
    * SHORT: Ardiskik 2 KIRMIZI HA mumu VE fiyat < EMA(200)
  - Emir / TP / SL: Her zaman BORSANIN GERCEK FIYATI (normal mum) uzerinden yapilir.
    HA kapanis fiyati bir ortalamadir, emir veya SL/TP'ye uygun degildir.

Cikis: position_manager tarafindan yonetilir (TP / AI TTP / Partial TP / SL).
DCA: Bu strateji icin devre birakilmistir (useDCA = False).

GUVENLIK:
  - Sinyal SADECE kapanmis (sonlanmis) HA mumlara gore uretilir (repaint engeli).
  - Config'te enabled: false varsayilanindadir, tek bir secimle devre dusurulur.
"""

from .base import BaseStrategy


def _to_heikin_ashi(candles: list) -> list:
    """
    Normal mum listesini Heikin Ashi mum listesine donusturur.

    Girdi candle: {time, open, high, low, close, volume}
    Cikti candle: {time, ha_open, ha_high, ha_low, ha_close, volume, is_green, is_red}

    Formuller:
      ha_close = (open + high + low + close) / 4
      ha_open  = (onceki ha_open + onceki ha_close) / 2  (ilk mum icin (open+close)/2)
      ha_high  = max(high, ha_open, ha_close)
      ha_low   = min(low, ha_open, ha_close)
    """
    if not candles:
        return []

    ha_candles = []
    prev_ha_open = None
    prev_ha_close = None

    for i, c in enumerate(candles):
        o = float(c.get("open", 0) or 0)
        h = float(c.get("high", 0) or 0)
        l = float(c.get("low", 0) or 0)
        cl = float(c.get("close", 0) or 0)

        ha_close = (o + h + l + cl) / 4.0

        if prev_ha_open is None:
            ha_open = (o + cl) / 2.0
        else:
            ha_open = (prev_ha_open + prev_ha_close) / 2.0

        ha_high = max(h, ha_open, ha_close)
        ha_low = min(l, ha_open, ha_close)

        is_green = ha_close > ha_open
        is_red = ha_close < ha_open

        ha_candles.append({
            "time": c.get("time", 0),
            "ha_open": ha_open,
            "ha_high": ha_high,
            "ha_low": ha_low,
            "ha_close": ha_close,
            "volume": c.get("volume", 0),
            "is_green": is_green,
            "is_red": is_red,
        })

        prev_ha_open = ha_open
        prev_ha_close = ha_close

    return ha_candles


def _calc_ema(prices: list, period: int) -> list:
    """Klasik EMA (ilk deger SMA, sonra EMA formulu)."""
    if not prices or len(prices) < period:
        return [None] * len(prices)

    import numpy as np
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


class HATrendStrategy(BaseStrategy):
    name = "HA_TREND"

    def evaluate(self, candles: list, current_position: dict = None) -> dict:
        # Parametreler
        ema_period = int(self.params.get("emaPeriod", 200))
        long_enabled = bool(self.params.get("longTrade", True))
        short_enabled = bool(self.params.get("shortTrade", True))

        # Yeterli veri: EMA(200) + 2 HA mum icin en az 205 mum
        need = ema_period + 5
        if not candles or len(candles) < need:
            return {
                "signal": None,
                "reason": f"Yetersiz veri ({len(candles)}/{need})",
                "meta": {"ema": None, "ema_period": ema_period},
            }

        # Normal mumlardan HA mumlerine donustur (tum mumlar)
        ha_candles = _to_heikin_ashi(candles)

        # Sadece KAPANMIS mumlari al (son mum haric) - repaint engeli
        closed_ha = ha_candles[:-1]
        if len(closed_ha) < 2:
            return {
                "signal": None,
                "reason": "Yetersiz kapanmis HA mum",
                "meta": {"ema": None, "ema_period": ema_period},
            }

        # Kapanmis mumların kapanis fiyati (gercek fiyat, EMA icin)
        closed_closes = [c["close"] for c in candles[:-1]]
        ema = _calc_ema(closed_closes, ema_period)
        current_ema = ema[-1] if ema else None
        if current_ema is None:
            return {
                "signal": None,
                "reason": "EMA hesaplanamadi",
                "meta": {"ema": None, "ema_period": ema_period},
            }

        # Emir icin guncel (aktif) mum fiyati (gercek fiyat)
        current_price = candles[-1]["close"]
        candle_time = candles[-1]["time"]

        # Son 2 kapanmis HA mumunun rengi
        ha_1 = closed_ha[-1]  # en son kapanmis HA
        ha_2 = closed_ha[-2]  # oncesi

        two_green = ha_1["is_green"] and ha_2["is_green"]
        two_red = ha_1["is_red"] and ha_2["is_red"]

        # Guncel HA mumunu da meta'ya ekle (debug icin)
        ha_current = ha_candles[-1]  # aktif (kapanmamis) HA

        meta = {
            "ema": current_ema,
            "ema_period": ema_period,
            "candle_time": candle_time,
            "current_price": current_price,
            "ha_current_close": ha_current["ha_close"],
            "ha_current_open": ha_current["ha_open"],
            "ha_1_close": ha_1["ha_close"],
            "ha_1_open": ha_1["ha_open"],
            "ha_2_close": ha_2["ha_close"],
            "ha_2_open": ha_2["ha_open"],
            "two_green": two_green,
            "two_red": two_red,
        }

        # Pozisyon aciksa yeni sinyal yok
        if current_position:
            return {
                "signal": None,
                "reason": f"Pozisyon acik, EMA{ema_period}={current_ema:.6f}",
                "meta": meta,
            }

        # LONG: Ardiskik 2 YESIL HA + Fiyat > EMA(200)
        if two_green and current_price > current_ema and long_enabled:
            dev = (current_price - current_ema) / current_ema * 100
            return {
                "signal": "LONG",
                "reason": (
                    f"HA_TREND LONG: 2 yesil HA mum + EMA{ema_period} ustunde "
                    f"({current_price:.6f} > {current_ema:.6f}, +{dev:.2f}%)"
                ),
                "entry_price": current_price,
                "meta": meta,
            }

        # SHORT: Ardiskik 2 KIRMIZI HA + Fiyat < EMA(200)
        if two_red and current_price < current_ema and short_enabled:
            dev = (current_ema - current_price) / current_ema * 100
            return {
                "signal": "SHORT",
                "reason": (
                    f"HA_TREND SHORT: 2 kirmizi HA mum + EMA{ema_period} altinda "
                    f"({current_price:.6f} < {current_ema:.6f}, -{dev:.2f}%)"
                ),
                "entry_price": current_price,
                "meta": meta,
            }

        return {
            "signal": None,
            "reason": (
                f"Sinyal yok (HA: {ha_1['ha_close']:.6f}/{ha_2['ha_close']:.6f}, "
                f"EMA{ema_period}={current_ema:.6f}, Fiyat={current_price:.6f})"
            ),
            "meta": meta,
        }
