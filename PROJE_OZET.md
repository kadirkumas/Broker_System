# PROJE OZETI (otomatik uretildi: 2026-12-03 10:37)
Kok: Broker_System

## 1. Dizin Agaci
```
.env  (gizli)
.gitignore  [772 B, - satir]
Broker Yonetim Paneli.bat  [16014 B, - satir]
CLOUD  [76 B, - satir]
FIX_TAKIP.md  [15503 B, - satir]
GitHub Push.bat  [2574 B, - satir]
PROJE_RAPORU_v2.3.txt  [20133 B, - satir]
Short  [14 B, - satir]
backend sunucu.bat  [129 B, - satir]
broker-yedek.bat  [2525 B, - satir]
check-sync.bat  [553 B, - satir]
cloud acil durum kartı.txt  [943 B, - satir]
local_files.json  [2890 B, 45 satir]
örnek PROJE DOKUMANI.txt  [14973 B, - satir]
Patch\yeni\HA_TREND_Plan.txt  [4539 B, - satir]
Patch\yeni\check_backup_status.py  [1242 B, 34 satir]
Patch\yeni\check_local_db.py  [370 B, 10 satir]
Patch\yeni\check_proje_ozet.py  [6509 B, 192 satir]
Patch\yeni\check_sync_diff.py  [7903 B, 269 satir]
Patch\yeni\db_check.py  [5500 B, 161 satir]
Patch\yeni\enable_hourly.py  [677 B, 25 satir]
Patch\yeni\f582_dca_align.py  [1762 B, 50 satir]
Patch\yeni\f583_dca_align_fix.py  [1811 B, 50 satir]
Patch\yeni\f584_rollback.py  [877 B, 25 satir]
Patch\yeni\f585_dca_leverage_margin.py  [2246 B, 51 satir]
Patch\yeni\f586_align_initial_price.py  [2854 B, 68 satir]
Patch\yeni\f587_dca_price_align.py  [1649 B, 50 satir]
Patch\yeni\f588_dca_avg_align.py  [1691 B, 50 satir]
Patch\yeni\generate_final_report.py  [0 B, 0 satir]
Patch\yeni\generate_master_doc.py  [9008 B, 134 satir]
Patch\yeni\get_local_files.py  [1541 B, 40 satir]
backend\__init__.py  [0 B, 0 satir]
backend\backtest_engine.py  [51524 B, 1333 satir]
backend\blocked_symbols.txt  [886 B, - satir]
backend\bot_config.default.json  [4215 B, 157 satir]
backend\bot_config.json  [5615 B, 209 satir]
backend\bot_data.db  [7503872 B, - satir]
backend\broker_data.db  [0 B, - satir]
backend\chart_settings.json  [343 B, 16 satir]
backend\database.py  [11113 B, 266 satir]
backend\indicators.py  [2780 B, 92 satir]
backend\main.py  [102425 B, 2686 satir]
backend\order_manager.py  [59536 B, 1252 satir]
backend\position_manager.py  [93584 B, 1894 satir]
backend\strategy_engine.py  [68072 B, 1486 satir]
backend\telegram_notifier.py  [5058 B, 143 satir]
backend\trading.db  [0 B, - satir]
backend\strategies\__init__.py  [519 B, 10 satir]
backend\strategies\asap.py  [10549 B, 293 satir]
backend\strategies\base.py  [844 B, 29 satir]
backend\strategies\deep_hunter.py  [5743 B, 157 satir]
backend\strategies\dynamic_grid.py  [10686 B, 283 satir]
backend\strategies\dynamic_grid_reel.py  [14206 B, 353 satir]
backend\strategies\ema_trend.py  [3611 B, 113 satir]
backend\strategies\gridbot.py.removed_backup  [5867 B, - satir]
backend\strategies\ha_trend.py  [7180 B, 212 satir]
backend\strategies\hybrid_dca.py  [4620 B, 119 satir]
backend\strategies\rsi_scalper.py  [3946 B, 109 satir]
frontend\chart.js  [616592 B, 12899 satir]
frontend\favicon.svg  [1199 B, - satir]
frontend\index.html  [157351 B, 2173 satir]
frontend\style.css  [163054 B, 5919 satir]
frontend\zoom_controls.js  [8268 B, 222 satir]
frontend\mobile\index.html  [15666 B, 364 satir]
frontend\mobile\mobile.css  [38403 B, 1556 satir]
frontend\mobile\mobile.js  [56692 B, 1551 satir]
```

Yedek dosya sayisi (.bak*): 6
- frontend\chart.js.bak_f582
- frontend\chart.js.bak_f583
- frontend\chart.js.bak_f585
- frontend\chart.js.bak_f586
- frontend\chart.js.bak_f587
- frontend\chart.js.bak_f588

## 2. Python Modulleri
### backend\__init__.py
- import: 

### backend\backtest_engine.py
- import: backend, datetime, time, traceback
- def _parse_trailing_steps(steps_str) :15 
- def _get_ai_ttp_pct(steps, profit_pct, pos) :35 Ratchet - geri donmez.
- def _interval_to_minutes(interval) :80 
- def get_max_days_for_interval(interval) :98 
- def clamp_date_range(start_ms, end_ms, interval) :103 start_ms cok eskiyse interval'e gore kirp.
- def create_task(task_id, symbol, strategy, params, initial_balance, interval) :124 
- def get_task(task_id) :140 
- def get_strategy(name, params) :144 
- def _fetch_all_klines(client, symbol, interval, start_ms, end_ms, mode) :162 Binance'ten paginated klines ceker. mode: futures | spot
- def _klines_to_candles(klines) :199 
- def _get_listing_date(client, symbol, mode) :213 Sembolun ilk kline zamanini bulur (ms). mode: futures | spot
- def _close_position(pos, exit_price, reason, balance, closed_trades, exit_time) :225 
- def _partial_close(pos, exit_price, close_vol, balance, closed_trades, exit_time) :254 
- def run_grid_reel_backtest(task_id, client, symbol, params, initial_balance, interval, start_date, end_date, mode) :288 DYNAMIC_GRID_REEL icin gercek grid simulasyonu.
- def run_backtest_sync(task_id, client, symbol, strategy_name, params, initial_balance, interval, start_date, end_date, mode) :569 
- def run_funding_backtest(task_id, client, symbol, params, initial_balance, interval, start_date, end_date, mode) :898 Funding Arbitrage backtest.
- def run_backtest_multi_sync(task_id, client, symbols_list, strategy_name, params, initial_balance, interval, start_date, end_date, mode) :1242 F526: Coklu sembol backtest - her sembol bagimsiz, sonuclar toplanir.

### backend\database.py
- import: os, sqlite3
- def init_db() :7 
- def get_db_connection() :255 

### backend\indicators.py
- import: numpy
- def calculate_hl2(highs, lows) :3 (High + Low) / 2 medyan fiyat hesabı
- def calculate_wma(data, period) :7 Ağırlıklı Hareketli Ortalama (WMA)
- def calculate_hull_ma(prices, period) :19 HULL MA = WMA(2 * WMA(n/2) - WMA(n)), sqrt(n)
- def calculate_rsi(prices, period) :39 TradingView uyumlu Wilder Smoothing RSI (Periyot: 7)
- def calculate_ema(prices, period) :60 Exponential Moving Average (EMA).

### backend\main.py
- import: asyncio, backend, base64, binance, contextlib, csv, datetime, dotenv, fastapi, hashlib, io, json, os, pathlib, secrets, shutil, signal, sqlite3, starlette, threading, time, urllib, uuid
- ENDPOINT'ler:
  - GET /api/binance/exchangeInfo/{market_type} -> proxy_exchange_info_f417 (satir 384)
  - GET /api/binance/ticker/{market_type} -> proxy_ticker_f417 (satir 401)
  - GET /api/binance/klines/{market_type} -> proxy_klines_f417 (satir 426)
  - POST /api/dev/stop -> dev_stop (satir 462)
  - POST /api/dev/restart -> dev_restart (satir 473)
  - GET /m -> mobile_index (satir 490)
  - GET /mobile -> mobile_index_alias (satir 496)
  - GET / -> read_index (satir 502)
  - GET /favicon.ico -> favicon (satir 518)
  - GET /api/risk/status -> risk_status (satir 634)
  - GET /api/wallet -> get_wallet (satir 664)
  - GET /api/bot/status -> get_bot_status (satir 744)
  - GET /api/engine/status -> engine_status (satir 752)
  - GET /api/symbols/list -> symbols_list (satir 757)
  - GET /api/engine/signals -> engine_signals (satir 771)
  - GET /api/engine/config -> get_engine_config (satir 776)
  - GET /api/chart-settings -> get_chart_settings (satir 809)
  - POST /api/chart-settings -> update_chart_settings (satir 815)
  - POST /api/engine/config -> update_engine_config (satir 824)
  - POST /api/engine/toggle -> toggle_engine (satir 865)
  - POST /api/engine/symbols/refresh -> refresh_symbols (satir 888)
  - GET /api/engine/recent-signals -> get_recent_signals (satir 897)
  - POST /api/trade/manual -> manual_order (satir 961)
  - POST /api/trade/open -> trigger_trade (satir 1039)
  - POST /api/telegram/hourly-report-now -> telegram_hourly_report_now (satir 1052)
  - POST /api/trade/close -> trigger_close (satir 1066)
  - POST /api/trade/close-all -> close_all_trades (satir 1086)
  - POST /api/trade/close-all-force -> close_all_trades_force (satir 1108)
  - GET /api/trade/active-with-pnl -> get_active_trades_with_pnl (satir 1330)
  - GET /api/trade/active -> get_active_trades (satir 1524)
  - GET /api/trade/history -> get_trade_history (satir 1532)
  - GET /api/stats/strategies -> get_strategy_stats (satir 1569)
  - GET /api/stats/daily -> get_daily_stats (satir 1608)
  - GET /api/stats/signals -> get_signal_stats (satir 1632)
  - GET /api/stats/funding -> get_funding_stats (satir 1657)
  - POST /api/stats/reset -> reset_stats (satir 1806)
  - GET /api/health/dca -> dca_health (satir 1819)
  - POST /api/admin/reset-all -> admin_reset_all (satir 1887)
  - POST /api/admin/clean-anomalies -> admin_clean_anomalies (satir 1917)
  - GET /api/grid/state/{symbol} -> get_grid_state (satir 1967)
  - GET /api/grid/state-all -> get_grid_state_all (satir 2014)
  - GET /api/funding/{symbol} -> get_funding (satir 2041)
  - GET /api/funding-batch -> get_funding_batch (satir 2066)
  - GET /api/commission/{symbol} -> get_commission (satir 2089)
  - DELETE /api/trade/history/{trade_id} -> delete_trade_history (satir 2108)
  - GET /api/telegram/status -> telegram_status (satir 2133)
  - POST /api/telegram/test -> telegram_test (satir 2142)
  - GET /api/stats/symbols -> get_symbol_stats (satir 2165)
  - POST /api/backtest/start -> backtest_start (satir 2211)
  - GET /api/backtest/status/{task_id} -> backtest_status (satir 2254)
  - GET /api/backtest/result/{task_id} -> backtest_result (satir 2266)
  - GET /api/backtest/csv/{task_id} -> backtest_csv (satir 2278)
  - GET /api/stats/symbols-by-count -> get_symbols_by_count (satir 2315)
  - GET /api/stats/long-short-pnl -> get_long_short_pnl (satir 2347)
  - GET /api/stats/close-reasons -> get_close_reason_stats (satir 2395)
  - POST /api/sync/db-receive -> sync_db_receive (satir 2649)
- def _f147_cache_get(key) :54 
- def _f147_cache_put(key, value) :62 
- def _f147_indexes_ensure() :74 F147: composite index'leri bir kez olustur.
- def _create_binance_client(max_retries, delay_sec) :140 F132: Binance client olustur, 502/503 alirsa retry.
- async def lifespan(app) :189 
- async def readonly_middleware(request, call_next) :260 
- async def auth_middleware(request, call_next) :282 Tum endpoint'leri HTTP Basic Auth ile korur.
- class NoCacheStaticFiles (satir 337)
  - async get_response(self, path, scope) :338 
- def _nocache_f207(response) :352 
- def no_cache_file_response(path, media_type) :360 FileResponse + cache header.
- def proxy_exchange_info_f417(market_type) :384 
- def proxy_ticker_f417(market_type) :401 
- def proxy_klines_f417(market_type, symbol, interval, limit) :426 
- async def dev_stop() :462 Backend process'ini kapatir (dev araci).
- async def dev_restart() :473 main.py mtime'ini gunceller -> uvicorn --reload yeniden baslatir.
- async def mobile_index() :490 Mobil dashboard (izole).
- async def mobile_index_alias() :496 Mobil dashboard alias.
- async def read_index(request) :502 
- async def favicon() :518 Tarayıcının otomatik istediği favicon.ico'yu SVG'ye yönlendirir.
- async def _get_futures_tickers_cached() :533 futures_ticker sonucu 10 sn cache.
- def _calc_risk_metrics_sync() :558 Kullanilan marjin / guncel bakiye * 100
- async def risk_status() :634 Anlik risk seviyesi.
- async def get_wallet() :664 
- async def get_bot_status() :744 
- async def engine_status() :752 
- async def symbols_list() :757 Bot'un taranan TUM sembol listesini dondurur.
- async def engine_signals() :771 
- async def get_engine_config() :776 
- def _load_chart_settings() :787 
- def _save_chart_settings(data) :798 
- def get_chart_settings() :809 Grafik ayarlarini chart_settings.json'dan dondurur (ayri dosya).
- def update_chart_settings(settings) :815 Grafik ayarlarini chart_settings.json'a kaydeder (ayri dosya).
- async def update_engine_config(new_cfg) :824 
- async def toggle_engine(active, force) :865 Motoru açar/kapatır. Kapatırken açık pozisyon uyarısı verir.
- async def refresh_symbols() :888 
- async def get_recent_signals(limit) :897 Sinyaller + kapanan işlemleri birleşik döner.
- async def manual_order(payload) :961 Manuel emir acma (MARKET / LIMIT).
- async def trigger_trade(symbol, side) :1039 
- async def telegram_hourly_report_now() :1052 F416 test: Saatlik raporu HEMEN gonder (saat basini beklemez).
- async def trigger_close(symbol) :1066 
- async def close_all_trades() :1086 FIX B3: Sadece KLASIK (grid olmayan) pozisyonlari kapatir.
- async def close_all_trades_force() :1108 F119 - Binance-driven close-all-force.
- async def get_active_trades_with_pnl() :1330 Aktif pozisyonlar + anlik PnL (Binance fiyatlarindan).
- async def get_active_trades() :1524 
- async def get_trade_history(limit, symbol) :1532 F147: symbol filtresi + LRU cache (15 sn TTL).
- async def get_strategy_stats() :1569 Her stratejinin performansı:
- async def get_daily_stats(days) :1608 Son N günün günlük PNL özeti.
- async def get_signal_stats() :1632 Sinyal istatistikleri + tutarlılık kontrolü.
- async def get_funding_stats() :1657 FUNDING_ARBITRAGE stratejisi icin ozet istatistik.
- async def reset_stats() :1806 Tüm istatistik verilerini sıfırlar (test için).
- async def dca_health() :1819 DCA saglik kontrolu:
- async def admin_reset_all() :1887 Test amaçlı: tüm sinyalleri, açık pozisyonları ve işlem geçmişini siler.
- async def admin_clean_anomalies(min_pnl_pct, min_ratio) :1917 Testnet fiyat hatasi kaynakli anormal islemleri siler.
- async def get_grid_state(symbol) :1967 Sembolun mevcut grid durumunu dondurur.
- async def get_grid_state_all() :2014 Tum aktif grid state'lerini dondurur (toplu).
- async def get_funding(symbol) :2041 Sembol icin anlik funding oranini ve sonraki funding zamanini doner.
- async def get_funding_batch(symbols) :2066 Birden fazla sembol icin funding oranlarini toplu doner.
- async def get_commission(symbol) :2089 Sembol icin gercek komisyon oranini doner (VIP + BNB dahil).
- async def delete_trade_history(trade_id) :2108 Belirtilen işlem kaydını DB'den kalıcı olarak siler.
- async def telegram_status() :2133 Telegram ayarları yapılmış mı?
- async def telegram_test() :2142 Test mesajı gönderir.
- async def get_symbol_stats(min_trades) :2165 Sembol başına kâr/zarar istatistikleri.
- async def backtest_start(payload) :2211 Backtest baslatir. F526: coklu sembol destegi (virgul veya ALL).
- async def backtest_status(task_id) :2254 
- async def backtest_result(task_id) :2266 
- async def backtest_csv(task_id) :2278 
- async def get_symbols_by_count(min_trades) :2315 Coin islem sayisina gore siralama (buyukten kucuge).
- def get_long_short_pnl() :2347 F578: Long/Short PnL dagilimi (Genel ve Strateji bazli).
- async def get_close_reason_stats() :2395 Kapanış sebeplerine göre analiz (TP/Trailing/SL).
- async def _sync_push_once() :2438 
- async def _build_hourly_report() :2498 Saatlik Telegram raporu icin metin olustur (HTML).
- async def _hourly_report_loop() :2590 Her tam saat basinda Telegram raporu gonder.
- async def _sync_loop() :2625 
- async def sync_db_receive(request) :2649 

### backend\order_manager.py
- import: backend, binance, sqlite3, time
- class OrderManager (satir 7)
  - __init__(self, client, symbol, test_mode) :14 
  - get_commission_rate(self, symbol) :27 Sembol icin gercek komisyon oranini Binance'ten ceker.
  - get_symbol_precision(self, symbol) :59 Exchange info'yu 5 dakika cache'ler.
  - _set_margin_type(self, symbol, mode) :77 F90a: Pozisyon acmadan once margin type degistir. Hata olursa yut.
  - _f140_verify_position(self, symbol, expected_side, retries) :99 F140: Emir sonrasi Binance'te pozisyon var mi? (retry ile)
  - _f140_cancel_tp_sl(self, symbol) :122 F140: Binance'teki varsayilan TP/SL emirlerini IPTAL et.
  - _get_symbol_lock(self, symbol) :143 F123: Sembol bazli asyncio.Lock dondurur (lazy init).
  - _has_open_position(self, symbol) :156 F123: Binance'te sembol icin acik pozisyon var mi? (DB'ye ek kontrol)
  - open_dca_position(self, symbol, side, base_amount_usdt, strategy_name, leverage, pt_enabled, pt_percent, pt_keep_dca, use_limit_order, limit_timeout_sec, fallback_market) :170 F123c: Global threading.Lock ile sarmalanmis versiyon.
  - open_dca_position_locked(self, symbol, side, base_amount_usdt, strategy_name, leverage, dca_levels, step_pct, tp_pct, sl_pct, pt_enabled, pt_percent, pt_keep_dca, use_limit_order, limit_timeout_sec, fallback_market) :187 İlk pozisyonu açar. DCA kademeleri position_manager tarafından yönetilir.
  - open_grid_position(self, symbol, side, base_amount_usdt, strategy_name, leverage, grid_group_id, grid_level, grid_side, grid_entry_price, grid_tp_price, use_limit_order, limit_timeout_sec, fallback_market) :372 F123c: Global threading.Lock ile sarmalanmis grid versiyonu.
  - open_grid_position_locked(self, symbol, side, base_amount_usdt, strategy_name, leverage, grid_group_id, grid_level, grid_side, grid_entry_price, grid_tp_price, use_limit_order, limit_timeout_sec, fallback_market) :388 Grid seviyesi icin TEK pozisyon acar.
  - _save_grid_to_db(self, symbol, side, total_vol, avg_price, strategy_name, initial_price, initial_vol, leverage, entry_is_maker, grid_group_id, grid_level, grid_side, grid_entry_price, grid_tp_price) :588 Grid pozisyonunu active_trades'e yazar (retry + leak fix).
  - close_grid_position(self, symbol, grid_group_id, grid_level) :638 Tek grid seviyesini kapatir.
  - open_manual_position(self, symbol, side, base_amount_usdt, strategy_name, leverage, order_mode, pt_enabled, pt_percent, pt_keep_dca, limit_price, limit_timeout, take_profit, trailing_steps, stop_loss) :688 F123c: Global threading.Lock ile sarmalanmis manuel versiyon.
  - open_manual_position_locked(self, symbol, side, base_amount_usdt, order_mode, leverage, limit_price, limit_timeout, take_profit, trailing_steps, stop_loss, pt_enabled, pt_percent, pt_keep_dca) :712 Manuel emir acar.
  - _wait_fill_and_get_price(self, symbol, order_id, timeout_sec) :877 FIX F97c: Robust fill helper.
  - close_position(self, symbol) :948 
  - _save_to_db(self, symbol, side, total_vol, avg_price, dca_count, strategy_name, initial_price, initial_vol, leverage, pt_enabled, pt_percent, pt_keep_dca, entry_is_maker) :994 ⚡ Retry + connection leak fix
  - _place_entry_order_with_fallback(self, symbol, side, qty, price_prec, timeout_sec, fallback) :1037 LIMIT emri gonderir, timeout'ta MARKET fallback yapar.
  - partial_close_position(self, symbol, close_usdt, current_price) :1150 Pozisyonun BELIRLI bir USDT hacmini kapatir.
  - _close_in_db(self, symbol, is_grid, grid_group_id, grid_level) :1232 Klasik pozisyon : is_grid=False  -> sadece is_grid_position=0 sil

### backend\position_manager.py
- import: asyncio, backend, json, time
- class PositionManager (satir 9)
  - __init__(self, client, order_manager) :10 
  - _save_trailing_state(self, symbol) :16 
  - _load_trailing_state_from_db(self) :31 
  - _parse_trailing_steps(steps_str) :58 "1.5:0.3, 2.5:0.2" -> [(1.5, 0.3), (2.5, 0.2)]
  - _get_ai_ttp_pct(self, steps, profit_pct, state) :80 Ratchet (geri donmez) kademeli trail yuzdesi.
  - async get_current_prices(self, symbols) :102 
  - get_all_open_positions(self) :164 
  - _get_strategy_params(self, strategy_name, strategies_config) :170 
  - async _get_atr_pct_for_symbol(self, symbol, ttl_sec, interval) :216 Son 30 mumun ATR%'sini hesaplar. Cache 60 sn (interval bazli).
  - async _get_momentum_for_symbol(self, symbol, ttl_sec, interval) :257 Son 5 mumun ortalama dusus hizi (%/mum). Cache 60 sn (interval bazli).
  - async _get_dip_position(self, symbol, interval, ttl_sec) :291 Fiyatin son 20 mumun range'indeki pozisyonu.
  - async _check_dca(self, pos, current_price, sCfg) :333 Fiyat DCA kademesine düştüyse yeni alım yapar.
  - async _get_funding_fee(self, symbol, entry_time, exit_time) :767 Binance'ten bu pozisyon icin odenen/alinan funding ucretini ceker.
  - _reset_stuck_pt_flags(self) :789 Test modunda yanlislikla pt_done=1 yapilmis ama pt_volume=0 olan
  - async _execute_partial_close(self, symbol, exit_price, close_vol_usdt, pt_percent, reason) :810 Pozisyonun BELIRLI bir USDT hacmini kapatir ve trade_history'e AYRI satir yazar.
  - async _execute_close(self, symbol, exit_price, reason, force) :1061 
  - async _close_grid_group(self, symbol, group_id, reason) :1282 Recenter sonrasi eski grubun tum pozisyonlarini piyasa fiyatindan kapatir.
  - async _check_grid_positions(self, grid_positions, prices) :1324 Grid seviyelerini izler. Her seviyenin TP'si sabit (grid_tp_price).
  - async _execute_grid_close(self, pos, exit_price, reason) :1360 Grid seviyesini kapatir + trade_history'e yazar + OrderManager'i cagirir.
  - async monitor_positions(self, strategies_config) :1503 

### backend\strategy_engine.py
- import: asyncio, backend, binance, json, os, shutil, sqlite3, time
- def load_config() :97 Config'i okur. 5 sn cache (FIX K2).
- def _load_config_uncached() :109 Orijinal load_config govdesi (cache'siz).
- def save_config(cfg) :142 Config'i diske yazar.
- class StrategyEngine (satir 158)
  - __init__(self, client, order_manager, position_manager) :159 
  - _load_blocked_symbols(self) :187 F169: backend/blocked_symbols.txt dosyasindan bloklu sembolleri okur.
  - async refresh_symbol_list(self) :218 
  - get_open_position(self, symbol) :241 
  - get_all_open_positions(self) :249 Tum acik pozisyonlari dondurur.
  - _check_risk_limits(self, side, skip_cross_ratio) :259 A1: Gunluk max zarar limiti (TR saatine gore)
  - async fetch_candles(self, symbol, interval, limit) :398 
  - _create_strategy(self, strategy_name, strat_cfg) :424 
  - _create_strategy_for_symbol(self, strategy_name, strat_cfg, symbol) :441 Symbol-bazli strategy instance cache.
  - _save_signal_to_db(self, signal_id, symbol, strategy_name, signal_type, price, qty, total_usdt, candle_time, created_ms, opened, skip_reason) :465 ⚡ Retry + connection leak fix
  - async _get_top_volatile(self, n) :513 En volatil N USDT-M futures coinini dondur.
  - async _get_asap_pool(self, strat_cfg) :570 ASAP icin 30 coinlik havuz sec. 4 filtre: hacim, pump, ATR, blocked.
  - async run_strategy(self, strategy_name, strat_cfg, candle_cache) :679 
  - _save_grid_state_to_db(self, symbol, strategy_name, snapshot) :773 Grid state'i DB'ye UPSERT et (her recenter'da).
  - async _process_symbol(self, symbol, strategy_name, strategy, strat_cfg, interval, candle_cache) :815 
  - async _process_symbol_locked(self, symbol, strategy_name, strategy, strat_cfg, interval, candle_cache) :822 
  - async _reconcile_loop(self) :1143 F125b: Her 60 sn'de DB ile Binance'i karsilastir, hayaletleri sil.
  - async _scan_loop(self) :1279 
  - _get_symbol_lock(self, symbol) :1311 Sembol bazlı asyncio.Lock döner (thread-safe).
  - async _check_delisted_symbols(self) :1320 Delist olmus sembolleri kontrol eder, acik pozisyonlari kapatir.
  - async _position_loop(self) :1398 
  - async start(self) :1425 
  - stop(self) :1459 
  - get_status(self) :1474 

### backend\telegram_notifier.py
- import: asyncio, dotenv, os, pathlib, requests
- def _get_credentials() :13 Telegram token ve chat_id'yi .env'den okur.
- def is_configured() :20 
- def _get_config_setting(key, default) :25 bot_config.json icindeki telegram ayarini okur. Varsayilan False.
- async def send_telegram_message(text, parse_mode, setting_key, force) :40 
- def _fmt_price(p) :69 Fiyatı okunabilir formatta döner.
- async def notify_signal(symbol, strategy, signal_type, price, total_usdt) :82 Yeni sinyal bildirimi.
- async def notify_close(symbol, trade_type, entry_price, exit_price, pnl_pct, net_pnl, reason, dca_count, leverage) :97 Pozisyon kapanış bildirimi (F226 - WINNER/LOSER).
- async def notify_error(message) :122 Hata bildirimi.
- async def notify_delisting(symbol) :128 Delist uyarısı.
- async def notify_startup() :134 Bot başlatıldığında.
- async def notify_shutdown(reason) :140 Bot durdurulduğunda.

### backend\strategies\__init__.py
- import: asap, deep_hunter, dynamic_grid, dynamic_grid_reel, ema_trend, hybrid_dca, rsi_scalper

### backend\strategies\asap.py
- import: base, numpy, time
- def _calc_rsi(closes, period) :18 Wilder smoothing RSI.
- def _calc_ema(prices, period) :45 EMA - son deger dondur. None padding ile.
- def _calc_atr(highs, lows, closes, period) :57 Son ATR degeri.
- def asap_set_cooldown(symbol, seconds, reason) :84 Engine/position_manager tarafindan cagrilir.
- def asap_get_cooldown(symbol) :90 Returns: {"until": ts, "reason": str} veya None
- def asap_check_cooldown(symbol) :95 Returns: (allowed: bool, remaining_sec: int, reason: str)
- def asap_inc_entry(symbol) :108 Entry count artir, yeni degeri dondur.
- def asap_get_entry_count(symbol) :114 
- def asap_reset(symbol) :118 
- class ASAPStrategy (satir 128)
  - __init__(self, params) :147 
  - evaluate(self, candles, current_position) :161 F194a: Sadece EMA200 trend. 5 katman kaldirildi.
  - on_tp(self, symbol) :213 
  - on_exit(self, symbol) :219 
  - on_entry(self, symbol) :225 
  - get_state_snapshot(self, symbol) :233 
  - reset_symbol(self, symbol) :242 
  - _check_cooldown(self) :250 
  - _check_time_exit(self, candles, pos) :257 Pozisyon maxHoldHours asildi VE zararda ise CLOSE sinyali.

### backend\strategies\base.py
- import: abc
- class BaseStrategy (satir 4)
  - __init__(self, params) :9 
  - evaluate(self, candles, current_position) :13 Mumları ve mevcut pozisyonu alır, sinyal döner.

### backend\strategies\deep_hunter.py
- import: base, numpy
- def _calc_rsi(closes, period) :20 Wilder smoothing RSI.
- def _calc_ema(prices, period) :52 Basit EMA (indicators.calculate_ema ile ayni mantik, izole).
- class DeepHunterStrategy (satir 71)
  - evaluate(self, candles, current_position) :74 

### backend\strategies\dynamic_grid.py
- import: base, numpy, time
- def _calc_sma(closes, period) :14 Basit hareketli ortalama - sadece son degeri doner.
- def _calc_atr(highs, lows, closes, period) :21 Wilder ATR - son deger.
- class DynamicGridStrategy (satir 42)
  - __init__(self, params) :46 
  - _calc_reference(self, candles) :56 Hibrit referans noktasi hesapla.
  - _build_levels(self, reference, top, bottom, grid_count, dist_type) :129 Asimetrik grid seviyeleri olustur.
  - evaluate(self, candles, current_position) :167 

### backend\strategies\dynamic_grid_reel.py
- import: base, dynamic_grid, time, uuid
- class DynamicGridReelStrategy (satir 27)
  - __init__(self, params) :30 
  - _state(self, symbol) :38 
  - reset_symbol(self, symbol) :53 
  - get_state_snapshot(self, symbol) :56 Symbol'un mevcut grid durumunu dondur (DB'ye kaydetmek icin).
  - _calc_reference(self, candles) :78 
  - _build_levels(self, reference, top, bottom, grid_count, dist_type) :139 
  - _find_tp_for_level(self, levels, level_index) :172 BUY  icin TP = bir ustteki seviye
  - evaluate(self, candles, current_position, symbol) :193 Yeni sinyal uretir. Acik pozisyon DB'de tutulur (position_manager izler).

### backend\strategies\ema_trend.py
- import: base, numpy
- def _calc_ema(prices, period) :17 Klasik EMA (ilk deger SMA, sonra EMA formulu).
- class EmaTrendStrategy (satir 36)
  - evaluate(self, candles, current_position) :39 

### backend\strategies\ha_trend.py
- import: base
- def _to_heikin_ashi(candles) :25 Normal mum listesini Heikin Ashi mum listesine donusturur.
- def _calc_ema(prices, period) :81 Klasik EMA (ilk deger SMA, sonra EMA formulu).
- class HATrendStrategy (satir 101)
  - evaluate(self, candles, current_position) :104 

### backend\strategies\hybrid_dca.py
- import: base, numpy
- def _calc_rsi(closes, period) :20 
- def _calc_ema(prices, period) :46 
- class HybridDcaStrategy (satir 62)
  - evaluate(self, candles, current_position) :65 

### backend\strategies\rsi_scalper.py
- import: base, numpy
- def _calc_rsi(closes, period) :5 Wilder smoothing RSI - frontend ile uyumlu.
- class RSIScalperStrategy (satir 37)
  - evaluate(self, candles, current_position) :40 

## 3. bot_config.json (maskeli)
```json
{
  "active": true,
  "scan_interval_seconds": 300,
  "position_check_seconds": 3,
  "max_symbols": 300,
  "auto_close_delisted": true,
  "daily_max_loss": 15,
  "max_open_positions": 50,
  "max_margin_ratio": 20,
  "max_long_ratio": 100,
  "max_short_ratio": 100,
  "margin_mode": "cross",
  "margin_presets": {
    "isolated": {
      "leverage": 3,
      "dcaMaxSteps": 3
    },
    "cross": {
      "leverage": 5,
      "dcaMaxSteps": 7
    }
  },
  "useLimitOrder": true,
  "limitTimeoutSec": 5,
  "fallbackToMarket": true,
  "strategies": {
    "RSI_SCALPER": {
      "enabled": true,
      "interval": "5m",
      "period": 7,
      "longOp": "<",
      "longVal": 15,
      "shortOp": ">",
      "shortVal": 150,
      "baseOrder": 15,
      "leverage": 5,
      "takeProfit": 1.5,
      "trailingSteps": "1.5:0.30, 2:0.20, 2.5:0.15, 3:0.12, 4:0.09, 4.5:0.05",
      "stopLoss": 5,
      "useDCA": false,
      "dcaDynamic": true,
      "dcaMinStep": 5,
      "dcaStepScale": 1.3,
      "dcaMaxSteps": 7,
      "volMultiplier": 1,
      "partialTPEnabled": true,
      "partialTPPercent": 50,
      "partialTPKeepDCA": true,
      "max_positions_per_strategy": "10"
    },
    "DYNAMIC_GRID": {
      "enabled": true,
      "interval": "5m",
      "mode": "long",
      "distributionType": "arithmetic",
      "gridCount": 20,
      "smaPeriod": 100,
      "pivotLookback": 100,
      "atrPeriod": 14,
      "atrMultiplier": 8,
      "minWidthRatio": 0.5,
      "maxWidthRatio": 0.8,
      "asymmetryRatio": 1.3,
      "recenterHours": 24,
      "recenterBuffer": 0.03,
      "baseOrder": 15,
      "leverage": 5,
      "takeProfit": 1.5,
      "trailingSteps": "1.5:0.30, 2:0.20, 2.5:0.15, 3:0.12, 4:0.09, 4.5:0.05",
      "stopLoss": 3,
      "useDCA": false,
      "dcaDynamic": true,
      "dcaMinStep": 5,
      "dcaStepScale": 1.3,
      "dcaMaxSteps": 7,
      "volMultiplier": 1,
      "partialTPEnabled": true,
      "partialTPPercent": 50,
      "partialTPKeepDCA": true,
      "max_positions_per_strategy": "9"
    },
    "DYNAMIC_GRID_REEL": {
      "enabled": false,
      "interval": "1m",
      "mode": "neutral",
      "distributionType": "arithmetic",
      "gridCount": 20,
      "smaPeriod": 100,
      "pivotLookback": 100,
      "atrPeriod": 14,
      "atrMultiplier": 8,
      "minWidthRatio": 0.5,
      "maxWidthRatio": 0.8,
      "asymmetryRatio": 1.3,
      "recenterHours": 24,
      "recenterBuffer": 0.03,
      "baseOrder": 12,
      "leverage": 5,
      "max_positions_per_strategy": ""
    },
    "DEEP_HUNTER": {
      "enabled": true,
      "interval": "5m",
      "emaPeriod": 200,
      "rsiPeriod": 7,
      "longTriggerPct": 5.5,
      "longRsiMax": 30,
      "longTrade": true,
      "shortTriggerPct": 15,
      "shortRsiMin": 80,
      "shortTrade": false,
      "baseOrder": 15,
      "leverage": 5,
      "takeProfit": 1.5,
      "trailingSteps": "1.5:0.30, 2:0.20, 2.5:0.15, 3:0.12, 4:0.09, 4.5:0.05",
      "stopLoss": 5,
      "useDCA": false,
      "dcaDynamic": true,
      "dcaMinStep": 5,
      "dcaStepScale": 1.3,
      "dcaMaxSteps": 7,
      "volMultiplier": 1,
      "partialTPEnabled": true,
      "partialTPPercent": 50,
      "partialTPKeepDCA": true,
      "max_positions_per_strategy": "10"
    },
    "EMA_TREND": {
      "enabled": true,
      "interval": "5m",
      "emaPeriod": 200,
      "longTrade": true,
      "shortTrade": false,
      "baseOrder": 15,
      "leverage": 5,
      "takeProfit": 2,
      "trailingSteps": "1.5:0.30, 2:0.20, 2.5:0.15, 3:0.12, 4:0.09, 4.5:0.05",
      "stopLoss": 3,
      "useDCA": false,
      "dcaDynamic": true,
      "dcaMinStep": 5,
      "dcaStepScale": 1.3,
      "dcaMaxSteps": 7,
      "volMultiplier": 1,
      "dcaMinDistancePct": 5,
      "dcaMinTimeMin": 15,
      "partialTPEnabled": true,
      "partialTPPercent": 50,
      "partialTPKeepDCA": true,
      "max_positions_per_strategy": "10"
    },
    "ASAP": {
      "enabled": true,
      "interval": "5m",
      "cooldownAfterTP": 1,
      "cooldownAfterExit": 1,
      "cooldownAfter3rdEntry": 1,
      "maxMoveLastHour": 8,
      "maxEmaDistance": 3.5,
      "rsiMaxBuy": 75,
      "rsiMinSell": 30,
      "rangeMaxBuy": 0.6,
      "rangeMinSell": 0.4,
      "rsiPeriod": 7,
      "emaFastPeriod": 20,
      "emaSlowPeriod": 200,
      "rangeLookback": 20,
      "moveLookback": 4,
      "trendNeutralPct": 0.15,
      "baseOrder": 15,
      "leverage": 5,
      "takeProfit": 1.5,
      "trailingSteps": "1.5:0.30, 2:0.20, 2.5:0.15, 3:0.12, 4:0.09, 4.5:0.05",
      "stopLoss": 5,
      "useDCA": false,
      "steps": "5, 13, 25, 40, 60",
      "dcaDynamic": true,
      "dcaMinStep": 5,
      "dcaStepScale": 1.3,
      "dcaMaxSteps": 7,
      "dcaMinDistancePct": 5,
      "dcaMinTimeMin": 15,
      "volMultiplier": 1,
      "partialTPEnabled": true,
      "partialTPPercent": 50,
      "partialTPKeepDCA": true,
      "symbolCount": 50,
      "minVolume24h": 10000000,
      "atrMinPct": 0.05,
      "atrMaxPct": 2,
      "maxMove24hPct": 20,
      "poolRefreshHours": 4,
      "maxOpenPositions": 50,
      "maxMarginRatio": 40,
      "dailyMaxLoss": 30,
      "maxHoldHours": 96,
      "maxPosPerSymbol": 1,
      "max_positions_per_strategy": "10"
    },
    "HYBRID_DCA": {
      "enabled": false,
      "interval": "5m",
      "max_positions_per_strategy": ""
    }
  },
  "telegram": {
    "send_hourly": true
  }
}
```

## 4. SQLite Sema (salt okunur)
### active_trades (49 satir)
```sql
CREATE TABLE active_trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            trade_type TEXT NOT NULL,
            total_vol REAL NOT NULL,
            avg_price REAL NOT NULL,
            dca_count INTEGER DEFAULT 0,
            entry_time INTEGER NOT NULL
        , strategy_name TEXT, initial_price REAL, initial_vol REAL, leverage INTEGER DEFAULT 1, pt_enabled INTEGER DEFAULT 0, pt_percent REAL DEFAULT 50, pt_done INTEGER DEFAULT 0, pt_volume REAL DEFAULT 0, pt_pnl REAL DEFAULT 0, pt_keep_dca INTEGER DEFAULT 1, entry_is_maker INTEGER DEFAULT 0, dca_history TEXT DEFAULT '[]', is_grid_position INTEGER DEFAULT 0, grid_group_id TEXT, grid_level INTEGER, grid_side TEXT, grid_entry_price REAL, grid_tp_price REAL, grid_created_at INTEGER, grid_state TEXT DEFAULT 'open')
```
### trade_history (688 satir)
```sql
CREATE TABLE trade_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT NOT NULL,
            trade_type TEXT NOT NULL,
            total_vol REAL NOT NULL,
            entry_price REAL NOT NULL,
            exit_price REAL NOT NULL,
            pnl_amount REAL NOT NULL,
            pnl_pct REAL NOT NULL,
            entry_time INTEGER NOT NULL,
            exit_time INTEGER NOT NULL
        , strategy_name TEXT, dca_count INTEGER DEFAULT 0, close_reason TEXT, leverage INTEGER DEFAULT 1, funding_fee REAL DEFAULT 0, is_partial INTEGER DEFAULT 0, commission REAL DEFAULT 0, initial_price REAL DEFAULT 0)
```
### signals (926 satir)
```sql
CREATE TABLE signals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            signal_id TEXT UNIQUE NOT NULL,
            symbol TEXT NOT NULL,
            strategy_name TEXT,
            signal TEXT NOT NULL,
            price REAL NOT NULL,
            qty REAL,
            total_usdt REAL,
            candle_time INTEGER,
            created_at INTEGER NOT NULL
        , opened_position INTEGER DEFAULT 0, skip_reason TEXT)
```
### grid_state (0 satir)
```sql
CREATE TABLE grid_state (
            symbol TEXT PRIMARY KEY,
            strategy_name TEXT NOT NULL,
            group_id TEXT,
            reference REAL,
            top REAL,
            bottom REAL,
            levels_json TEXT,
            interval TEXT,
            mode TEXT,
            recenter_ts INTEGER,
            updated_at INTEGER
        )
```
### trailing_state (0 satir)
```sql
CREATE TABLE trailing_state (
            symbol TEXT PRIMARY KEY,
            active INTEGER DEFAULT 0,
            hwm REAL,
            trail_pct REAL
        )
```

## 5. Frontend
### chart.js (118 fonksiyon)
proceed:15, doDelete:16, _sf:371, cleanup:1789, escHandler:1799, fetchStatus:1854, formatSignalDate:1951, pad:1953, updatePerfBox:2080, calcPerf:2099, calcYTD:2100, fetchLatest:3397, addLine:3559, _alignTfAL:3568, _alignTf:3632, formatSignalDate:3955, pad:3957, pad:4192, initPanelResizer:4391, setupTelegramHooks:4908, installHooks:5232, getTooltip:5679, findTipText:5689, positionTooltip:5702, showTip:5733, hideTip:5746, _gridCalcSMA:5878, _gridCalcATR:5890, _buildGridLevels:5918, _fmtDt:6666, _dhEma:6881, _dhRsi:6894, _sma:7110, _atr:7117, fmt:7650, loadState:7732, saveState:7738, _addEquityChartBtn:7977, _toggleHeaderBtns:8163, _fillBtSymbolFromChart:8251, _updateBtcBadge:8353, _ensureTip:8518, _buildContent:8551, _showTip:8594, _hideTip:8626, _attach:8638, _calcRadarScore:8681, _applyRadarFilterAndSort:8703, _updateRadarButton:8757, _loadChartSymbol:8827, _isStarTime:8997, _renderStars:9012, _ensureLayer:9171, _clearMeasure:9185, _fmtVol:9200, _fmtDuration:9208, _fmtPrice:9221, _renderMeasure:9230, _attachChart:9342, _tick:9452, _getBody:9484, _tagBotCards:9593, injectCSS:10189, buildTipContent:10288, showTip:10331, hideTip:10366, applyPreview:10524, getPaletteForId:10539, buildPalette:10543, injectPalettes:10587, injectCSS:10619, hook:10688, isEnabled:10870, injectCSS:10875, buildConfetti:10996, cleanReason:11015, doShowAnimation:11022, dbg:11095, eventTs:11103, checkNewCloses:11138, isAnimEnabled:11205, setAnimEnabled:11209, loadAnimSettings:11214, bindCheckboxChange:11221, hook:11232, injectDcaInputs:11304, hook:11347, shouldDismiss:11385, dismissSiren:11394, injectCSS:11403, playSirenBeep:11535, showOverlay:11563, updateStats:11612, hideOverlay:11623, checkRisk:11639, loadSlLiqData:11742, clearSlLiqLines:11770, drawSlLiqLines:11775, hookChangeSymbol:11851, hookUpdateChart:11865, updateAllCharts:11910, bindUI:11920, hook:11969, _bindDcaMutex:12079, _fetchActivePosSymbols:12152, _scrollToPosition:12199, _f106bEma:12300, tick:12457, start:12479, stop:12485, install:12512, restoreBtpTab:12546, restorePosSort:12585, refreshIfActive:12600, _ensureTip:12644, _buildContent:12673, _showTip:12710, _hideTip:12740

### index.html: 263 id, script'ler: ['https://unpkg.com/lightweight-charts@4.1.1/dist/lightweight-charts.standalone.production.js', '/static/chart.js', '/static/zoom_controls.js']
f90b-v6-style, scanner-status, scanner-dot, scanner-symbols, scanner-last-scan, scanner-signals-sep, scanner-signals, risk-badge, timeframe-box, tf-select, chart-type-select, btc-header-badge, btc-header-price, btc-header-pct, main-candle-timer, main-funding-badge, btn-layout-1, btn-layout-2, btn-layout-4, charts-grid, chart-wrapper-0, live-dot-0, overlay-sym-0, overlay-int-0, grid-toggle-0, ohlcv-0, active-inds-0, tvchart-0, labels-container-0, chart-wrapper-1, live-dot-1, overlay-sym-1, overlay-int-1, grid-toggle-1, ohlcv-1, active-inds-1, tvchart-1, labels-container-1, chart-wrapper-2, live-dot-2, overlay-sym-2, overlay-int-2, grid-toggle-2, ohlcv-2, active-inds-2, tvchart-2, labels-container-2, chart-wrapper-3, live-dot-3, overlay-sym-3, overlay-int-3, grid-toggle-3, ohlcv-3, active-inds-3, tvchart-3, labels-container-3, bottom-trade-panel, tab-positions, btp-count, tab-history, btp-hist-count, tab-daily, btp-daily-count, btp-strat-filter, daily-pnl-header, daily-total-pnl, calendar-btn, btp-search-input, btp-search-clear, btp-fullscreen-btn, btp-toggle-btn, table-positions, psort-symbol, psort-type, psort-totalVol, pos-total-vol, pos-total-margin, psort-avgPrice, psort-currentPrice, psort-pnl, pos-gross-profit, pos-gross-loss, psort-entryTime, btp-tbody-positions, table-history, hist-sort-icon, btp-tbody-history, table-daily, dsort-symbol, dsort-type, dsort-totalVol, dsort-entryPrice, dsort-exitPrice, dsort-pnl, dsort-exitTime, btp-tbody-daily, drag-me, sidebar-toggle, sidebar, sidebar-upper, watchlist-module, count-futures, count-spot, ws-search, radar-toggle-btn, sort-symbol, sort-price, sort-change, watchlist-futures, watchlist-spot, panel-v-resizer, signal-panel-module, signal-log, mo-symbol, mo-symbol-clear, mo-symbol-value, mo-symbol-list, mo-base-order, mo-leverage, mo-limit-price, mo-tp, mo-sl, mo-ttp, mo-pt-enabled, mo-pt-percent, mo-preview-margin, mo-preview-commission, mo-preview-total, mo-preview-size, mo-submit-btn, wallet-modal, wallet-search, wallet-table, wallet-tbody, daily-report-modal, daily-modal-summary, daily-report-tbody, daily-modal-count, daily-modal-wins, daily-modal-losses, daily-modal-winrate, calendar-modal, cal-month-total, cal-month-title, cal-grid, cal-sum-trades, cal-sum-wins, cal-sum-losses, backtest-modal, bt-header-actions, bt-form-section, bt-mode-toggle, bt-symbol, bt-symbol-list, bt-strategy, bt-interval, bt-balance, bt-start-date, bt-params-section, bt-params-content, bt-run-btn, bt-bat-btn, bt-progress-section, bt-progress-pct, bt-progress-fill, bt-progress-msg, bt-result-section, bt-m-trades, bt-m-pnl, bt-m-pct, bt-m-wr, bt-m-dd, bt-m-final, bt-equity-chart, bt-trades-total, bt-trades-table, stats-modal, stats-total-trades, stats-total-pnl, stats-total-wr, stats-days, stats-content, indicator-modal, ind-search-input, ind-config-modal, config-title, config-body, bot-config-modal, bot-modal-status-pill, bot-modal-status-dot, bot-modal-status-text, cfg-scan-interval, cfg-position-interval, cfg-max-symbols, cfg-auto-close-delisted, cfg-use-limit-order, cfg-limit-timeout, cfg-fallback-market, cfg-daily-max-loss, cfg-max-open-positions, cfg-max-margin-ratio, cfg-max-long-ratio, cfg-max-short-ratio, cfg-chart-show-sl, cfg-chart-show-liq, margin-isolated-select, margin-cross-select, margin-preview-RSI_SCALPER, margin-preview-DYNAMIC_GRID, margin-preview-EMA_TREND, margin-preview-DEEP_HUNTER, margin-preview-DYNAMIC_GRID_REEL, margin-preview-ASAP, bot-modal-trades-info, bot-modal-active-count, btn-start-bot, btn-stop-bot, risk-modal, risk-level-banner, risk-level-icon, risk-level-text, risk-capital, risk-used, risk-free, risk-liq-dist, risk-bar-pct, risk-bar-fill, risk-positions, risk-directions, risk-leverage, risk-total-pos, risk-warning-box, risk-warning-text, risk-critical-overlay, risk-critical-detail, rc-margin, rc-free, rc-liq, chart-settings-modal, cs-margin-top, cs-margin-bottom, cs-right-offset, cs-show-stars, cs-show-border, cs-bg-up, cs-bg-down, cs-show-wick, cs-wick-up, cs-wick-down, cs-show-candle-border, cs-border-up, cs-border-down, cs-sidebar-width, cs-watchlist-width, cs-toast-width, cs-label-width, cs-label-font, cs-tg-signals, cs-tg-closes, cs-tg-delist, tg-test-btn, tg-status-badge, cs-anim-enabled

## 6. .env degisken ISIMLERI (degerler yok)
- BINANCE_API_KEY
- BINANCE_API_SECRET
- BINANCE_TESTNET
- SIMULATE_ORDERS
- BOT_SYMBOL
- TELEGRAM_BOT_TOKEN
- TELEGRAM_CHAT_ID
- ADMIN_USERNAME
- ADMIN_PASSWORD
- SYNC_MODE
- CLOUD_SYNC_URL
- SYNC_TOKEN
- SYNC_INTERVAL_SEC

## 7. Patch klasoru
- yeni: 17 dosya
  - HA_TREND_Plan.txt
  - check_backup_status.py
  - check_local_db.py
  - check_proje_ozet.py
  - check_sync_diff.py
  - db_check.py
  - enable_hourly.py
  - f582_dca_align.py
  - f583_dca_align_fix.py
  - f584_rollback.py
  - f585_dca_leverage_margin.py
  - f586_align_initial_price.py
  - f587_dca_price_align.py
  - f588_dca_avg_align.py
  - generate_final_report.py
  - generate_master_doc.py
  - get_local_files.py