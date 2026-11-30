# FIX TAKİP — Broker_System Backend

> Bu dosya, yapılan düzeltmeleri ve kalan işleri hatırlamak için tutulur.
> "Ne kaldı / durum ne?" sorulduğunda bu dosya okunup özetlenir.

## 🔁 Yeni Oturum Devir Notu (27.11.2026)

> Yeni sohbete geçerken bu dosyayı okut. Aşağıdaki "Başlangıç Promptu"nu kopyala-yapıştır.

### Durum
- Backend çalışıyor: `127.0.0.1:8000`, `/docs` 200.
- Son restart: **27.11.2026 12:05:12** (`symbol` fix canlı).
- **Tamamlananlar:** trailing_state tablosu + bayat temizlik, close-all-force PnL, saatlik Telegram raporu, `symbol` UnboundLocalError, DCA hacim teşhisi, ASAP `volMultiplier=1.0`, "Hacim Çarpanı" alanının DCA Dinamik'e taşınması, `dcaVolMultiplier`'ın tamamen kaldırılması.
- **Açık karar:** max kademe — fiili `cross 4 / isolated 3`, strateji `dcaMaxSteps=7`. A: 4 kalsın, B: cross 7 olsun (preset + UI hardcode değişir), C: preset kaldırılsın.
- **Bekleyen fix'ler:** `indicators.py` tekrarları, `bot_engine.py` ölü kod, `strategy_engine.py` `test_symbol`, `order_manager.py` `time.sleep`/`self.symbol`, async içinde `threading.Lock`, `/api/dev/stop` `os._exit(0)`, `backtest_engine.py` funding `balance`, 56 kayıtta kozmetik `close_reason` yüzdesi.
- **Son yedekler:** `*_20261127_124627` (`bot_config.json`, `bot_config.default.json`, `position_manager.py`, `index.html`). Önceki yedekler ilgili bölümlerde.

### Başlangıç Promptu (yeni sohbet)
```text
Broker_System backend projesinde devam ediyoruz. Önce FIX_TAKIP.md dosyasını tamamen oku ve özetle.
Sonra "Sıradaki Düzeltmeler" ve "Yeni Oturum Devir Notu" bölümlerine göre kaldığın yerden devam et.
Kod değişikliğinden önce zaman damgalı yedek al. Her işlemden sonra "🚀 Şimdi Ne Yapacaksın?" adımları ver.
İlk iş: max kademe kararını (A: cross 4 kalsın, B: cross 7 olsun, C: preset kaldır) bana sor.
```


## ✅ Tamamlanan

### 1) trailing_state tablosu (database.py)
- `backend/database.py` içine `trailing_state (symbol, active, hwm, trail_pct)` tablosu eklendi.
- Canlı DB'de tablo doğrulandı: VAR, sütunlar doğru, kayıt sayısı 0.
- Yedekler:
  - `backend/database.py.bak_20261126_173936`
  - `backend/bot_data.db.bak_20261126_173936`

### 2) trailing_state bayat satır temizliği (position_manager.py)
- `_load_trailing_state_from_db`: açık pozisyonu olmayan satırlar yüklenmeden **siliniyor**.
- `_execute_close`: tam kapanışta `DELETE FROM trailing_state WHERE symbol = ?`.
- `_execute_partial_close`: reconcile (pozisyon Binance'te yok) yollarında da siliniyor.
- Mevcut bayat `ZECUSDT` satırı canlı DB'den temizlendi (test edildi).
- Yedekler:
  - `backend/position_manager.py.bak_20261126_181815`
  - `backend/bot_data.db.bak_20261126_181815`

### 3) close-all-force PnL düzeltmesi (main.py)
- `close_all_trades_force` içinde tanımsız `binance_positions` yerine `open_pos_map` kullanıldı.
- Kapanış fiyatı Binance ham alanından (`markPrice`) alınıyor; yoksa `avg_price` fallback.
- Sonuç: force-close sonrası `trade_history`'ye **gerçek PnL** yazılıyor (önceden hep 0).
- Doğrulama: BUY 100→105 = +5 USDT / +%5, SELL 100→95 = +5 / +%5.
- Yedekler:
  - `backend/main.py.bak_20261126_182706`
  - `backend/bot_data.db.bak_20261126_182706`
- Canlıya alma: backend restart doğrulandı (süreç başlangıcı 18:38 > dosya mtime 18:28; API `/docs` → 200).

### 4) Saatlik Telegram raporu (bot_config.json)
- **Neden gelmiyordu:** `bot_config.json` → `telegram.send_hourly = false`. Koda sonradan eklenen
  `if not _get_config_setting("send_hourly", False): continue` gate'i yüzünden loop her saat başı sessizce atlıyordu.
- `.env` ve kimlik doğrulandı: `TELEGRAM_CHAT_ID` var, API `configured: true`, `SYNC_MODE=master`.
- **Yapılan:** `send_hourly: true` yapıldı; JSON doğrulandı.
- Test: `POST /api/telegram/hourly-report-now` → `success, length=211`.
- Telegram API: `getMe ok` (bot: paralar_paralar_bot), `getChat ok` (private: kadirkumas).
- Yedek: `backend/bot_config.json.bak_20261127_090244`
- ⚠️ Not: UI'dan ayar kaydedilirse `send_hourly` tekrar false'a dönebilir; UI'daki toggle da açık tutulmalı.

## ⏳ Bekleyen Doğrulama

- [x] **"DB kontrol et"** → kayıt yazıldı ✅
  - Kanıt: `ZECUSDT | active=1 | hwm=678.04 | trail_pct=0.002`
  - ZECUSDT aynı zamanda PT tetiklenmiş pozisyon (`pt_done=1`), hâlâ açık.
  - PT sonrası state **sıfırlanmıyor** (kod `pass`, HWM korunuyor).
- [x] Backend restart sonrası kontrol ✅
  - `trailing_state`: **0 kayıt**, bayat: **0**, aktif pozisyon: **87**
  - Yükleme + bayat temizliği birlikte çalışıyor.

## 🔧 Sıradaki Düzeltmeler (öncelik sırası)

- [x] **2) `main.py:1269` — `binance_positions` tanımsız** ✅ DÜZELTİLDİ
  - `open_pos_map` + `markPrice` ile gerçek kapanış fiyatı; PnL artık 0 değil.
- [x] **3) `position_manager.py:1332 / 1525` — `tp_pct` tanımsız** ✅ DÜZELTİLDİ
  - `position_manager.py` içindeki iki `NILUSDT` debug satırından tanımsız `tp_pct` referansı kaldırıldı.
  - NILUSDT açık pozisyon oluştuğunda exception / tüm pozisyonların izlenmemesi riski ortadan kaldırıldı.
- [x] **4) `indicators.py` — tekrarlanan fonksiyonlar** ✅ DÜZELTİLDİ
  - `calculate_hl2`, `calculate_wma`, `calculate_hull_ma` tekrar eden tanımları silindi; sadece ilk tanımlamalar (satır 3, 7, 19) kaldı.
  - Yedek: `backend/indicators.py.bak_20261127_224228`
  - `py_compile` doğrulandı.
- [x] **5) `bot_engine.py` — ölü kod** ✅ DÜZELTİLDİ
  - `BotEngine` sınıfı kendi dosyası dışında hiçbir yerde import edilmemiş (doğrulandı: grep sonucu sadece kendi tanımı ve FIX_TAKIP notu).
  - Dosya silindi, yedek: `backend/bot_engine.py.bak_20261127_224801`

## 🆕 Yeni Tespitler

- [x] **`position_manager.py:1803` — yanıltıcı log** ✅ DÜZELTİLDİ
  - `[PARTIAL-TP] ... trailing RESET` logu → `trailing HWM KORUNDU` olarak düzeltildi (gerçekte `pass`, HWM korunuyordu).
  - Yedek: `backend/position_manager.py.bak_20261127_224952`
  - `py_compile` doğrulandı.
- [x] **close_reason yüzdesi yanıltıcı (56 kayıt)** ✅ DÜZELTİLDİ — PnL doğru
  - Denetim: 2172 kayıtta kayıtlı `pnl_pct`, `entry_price`/`exit_price` ile birebir tutarlı (**0 uyumsuz**).
  - Sorun: 56 kayıtta reason metnindeki yüzde gerçek PnL'den >1 puan farklı
    (ör. ZECUSDT `PARTIAL TP (4.63%)` ↔ gerçek `-5.49%`).
  - Çözüm: `position_manager.py:1782` — `reason` metninde `profit_pct` yerine `pos.get('pnl_pct', profit_pct*100)` kullanıldı (gerçek PnL değerini alır).
  - Yedek: `backend/position_manager.py.bak_20261127_225733`
  - `py_compile` doğrulandı.
- [x] **`position_manager.py` — kapanışta `trailing_state` DB satırı silinmiyor** ✅ DÜZELTİLDİ
  - `_load`'da stale temizliği + `_execute_close`/reconcile yollarında DELETE eklendi.
  - Kanıt (önce): `ZECUSDT` pozisyonu kapalı ama DB'de `active=1, hwm=678.5` satırı duruyordu.
  - Şimdi canlı DB'de `trailing_state` boş.
- [x] **`position_manager.py` — `_check_dca` içinde `symbol` UnboundLocalError** ✅ DÜZELTİLDİ
  - Eski kod `dca_count >= 7` olunca `print(f"...{symbol}...")` diyordu ama `symbol` daha sonra (satır 374) tanımlanıyordu.
  - Python bunu yerel değişken saydığı için **UnboundLocalError** → DCA kontrolü/pozisyon döngüsü kırılabilirdi.
  - `pos.get('symbol', '?')` yapıldı; ayrıca tekrar eden `return False` kaldırıldı.
  - Yedek: `backend/position_manager.py.bak_20261127_114211`

## 🔎 DCA Hacim Anomalisi — Teşhis (BULLAUSDT / AKEUSDT)

- **Gerçek yatırılan (entry notional):**
  - BULLAUSDT (ASAP, SHORT): initial 15.00 + DCA 17.95/21.57/25.80/30.15/37.23 = **147.71 USDT** (entry marjin ~29.54 @5x)
  - AKEUSDT (DEEP_HUNTER, LONG): initial 15.00 + 6×~15.00 = **105.26 USDT** (entry marjin ~21.05 @5x)
- **DCA hacmi formülü:** `position_manager.py:598` → `step_vol = baseOrder * (volMultiplier ** new_count)`
  - ASAP `volMultiplier=1.2` → geometrik büyüme: 15×1.2¹=18.0, ×1.2⁵=37.32 (fill'e göre 17.95…37.23). **Kod/config ile birebir uyumlu.**
  - DEEP_HUNTER `volMultiplier=1` → her DCA düz 15.00. **Doğru.**
  - Frontend simülasyonu da aynı formülü kullanıyor (`chart.js`: `baseOrder * Math.pow(volMultiplier, dcaCount)`).
- **Kritik yanılgı — ekrandaki "Toplam Hacim"/"Marjin" güncel (mark) değer:**
  - API `/api/trade/active-with-pnl` canlı kanıt:
    - BULLAUSDT: `notional_actual=549.49`, `notional_at_entry=147.69`, `binance_initial_margin=109.90` (mark 0.06923)
    - AKEUSDT: `notional_actual=37.27`, `notional_at_entry=105.26`, `binance_initial_margin=7.45` (mark 0.001108)
  - Yani **547.89 / 37.13 = anlık mark notional**, **109.58 / 7.43 = anlık notional / 5**. Yatırılan tutar veya toplam DCA marjini değil.
  - BULLA fiyatı 3.7x yükseldiği için sayı şişiyor; AKE %74 düştüğü için küçülüyor. Bu yüzden "anomali" gibi görünüyor.
- **Ölü config:** `dcaVolMultiplier` (1.3) config'te var ama `_check_dca` hiç kullanmıyor; DCA boyutu `volMultiplier` ile hesaplanıyor. Ya kaldırılmalı ya da bilinçli olarak `step_vol`'a bağlanmalı (canlı işlem davranışını değiştirir → kullanıcı onayı gerekir).
- **Karar gereken nokta:** BULLA gibi DCA'ların düz 15 USDT kalması isteniyorsa ASAP `volMultiplier` → `1.0` yapılmalı (kod değişikliği gerekmez). Geometrik büyüme isteniyorsa mevcut davranış doğru.
- **Strateji bazlı hacim çarpanı (canlı config):** 5 aktif stratejide `volMultiplier` → RSI_SCALPER/DYNAMIC_GRID/DEEP_HUNTER/EMA_TREND = **1.0**, ASAP = **1.2**. `dcaVolMultiplier=1.3` hepsinde var ama **hiçbiri kullanmıyor**.
- **Fiili max DCA kademesi (B6 preseti):**
  - `margin_mode=cross` → `margin_presets.cross.dcaMaxSteps=4` → **max 4 DCA**
  - `margin_mode=isolated` → `margin_presets.isolated.dcaMaxSteps=3` → **max 3 DCA**
  - Strateji `dcaMaxSteps=7` ve UI'daki "Max Kademe 7" bu preset tarafından **eziliyor**.
  - UI kaydederken `margin_presets`'i sabit `isolated:3 / cross:4` yazıyor (`chart.js:1520-1523`); yani config'i elle 7 yapsan bile UI kaydı 4'e geri çeker.
  - BULLA'daki 5. DCA 22 Kasım'da, B6 kontrolü devreye girmeden önce açılmış; şu an aynı pozisyona 5. DCA gelmez.
- **Backend restart doğrulandı (27.11.2026 12:05:12):** süreç başlangıcı > `position_manager.py` mtime (11:42:17), `/docs` 200 → `symbol` düzeltmesi canlı.

## ✅ DCA UI/Config Temizliği (27.11.2026 12:46)

- **ASAP `volMultiplier` 1.2 → 1.0** yapıldı (diğer 4 strateji zaten 1.0). Yeni DCA'lar düz 15 USDT olacak.
- **"Hacim Çarpanı" alanı tüm stratejilerde "DCA Dinamik" bölümüne taşındı** (`frontend/index.html`).
  - Artık pasif "DCA Aktif" seçeneğinin yanında hacim parametresi durmuyor.
- **`dcaVolMultiplier` tamamen kaldırıldı** (hiçbir hesaplamada kullanılmıyordu):
  - `backend/bot_config.json` (5 strateji), `backend/bot_config.default.json`
  - `backend/position_manager.py` (defaults + `_get_strategy_params`)
  - `frontend/index.html` (5 input; RSI_SCALPER/DYNAMIC_GRID'de yanlışlıkla "LIQ Emniyet" etiketiyle duruyordu)
- Yedekler: `*_20261127_124627` (bot_config.json, bot_config.default.json, position_manager.py, index.html)
- Doğrulama: JSON OK, `py_compile` OK, HTML div aç/kapa 547/547, `dcaVolMultiplier` kalan 0, `volMultiplier` 5.
- **Max kademe netleştirmesi:** İki ayrı `dcaMaxSteps` var — strateji `7`, `margin_presets.cross` **4** / `isolated` **3**. B6 kontrolü preset'i uyguladığı için fiili sınır **cross 4 / isolated 3**. UI kaydı preseti sabit 3/4 yazıyor (`chart.js:1520-1523`); "Max Kademe 7" alanı tek başına yetmiyor. Karar bekliyor: 4 mü kalsın, 7 mi olsun?

## 📋 Rapordaki Diğer Maddeler (henüz ele alınmadı)

- [x] `strategy_engine.py` — `test_symbol` → `max_positions_per_strategy` ✅ DÜZELTİLDİ
  - Alan adı `test_symbol` (yanlış: "test sembolü" gibi görünüyor) → `max_positions_per_strategy` olarak değiştirildi.
  - 4 dosya güncellendi: `bot_config.json` (7), `bot_config.default.json` (5), `strategy_engine.py:697`, `chart.js` (3: satır 1450, 1555, 1557).
  - Yedekler: `*_20261128_002732`
  - `py_compile` + JSON doğrulaması başarılı.
- [x] `order_manager.py` — `self.symbol` / `time.sleep` ✅ DÜZELTİLDİ
  - `self.symbol` instance değişkeni kaldirildi. Symbol her metod cagrisinda zorunlu parametre olarak verilmeli (68 replacement).
  - `get_commission_rate(symbol)`, `get_symbol_precision(symbol)`, `close_position(symbol)`: `symbol: str = None` -> `symbol: str`.
  - `open_dca_position`, `open_grid_position`, `open_manual_position` (+ locked versiyonlari): `symbol: str` ilk parametre olarak eklendi.
  - `main.py`: `order_manager.symbol = symbol` atamalari kaldirildi (satir 1014, 1040).
  - `main.py:trigger_trade`: `open_dca_position` direkt cagri -> `await asyncio.to_thread(...)` ile sarildi (event loop bloke olmaz).
  - `strategy_engine.py`: `self.order_manager.symbol = symbol` kaldirildi (satir 1004), `open_dca_position` cagrisina `symbol=symbol` eklendi.
  - `time.sleep`: `asyncio.to_thread` icinde calisiyor (event loop'u bloke etmez).
  - Yedekler: `*_20261128_003632` (order_manager.py, main.py, strategy_engine.py)
  - `py_compile`: tum dosya OK.
- [x] `async` kod içinde `threading.Lock` kullanımı ✅ DEĞİŞTİRİLDİ / GÜVENLI
  - `order_manager.py`'deki `_thread_lock` (threading.Lock) `open_dca_position`, `open_grid_position`, `open_manual_position` wrapper metodlarında kullanılıyor.
  - Tüm çağrıcılar `asyncio.to_thread(...)` ile sarıldığı için bu metodlar thread havuzunda çalışır → `threading.Lock` doğru kilit türüdür (`asyncio.Lock` threadler arası çalışmazdı).
  - `main.py:trigger_trade` de `asyncio.to_thread` ile sarıldı.
  - `py_compile`: tüm dosya OK.
- [x] `/api/dev/stop` — `os._exit(0)` → graceful shutdown ✅ DÜZELTİLDİ
  - `os._exit(0)` (aninden process'i öldürür, DB/log temizlemesi yok) → `os.kill(os.getpid(), signal.SIGTERM)` (uvicorn'un graceful shutdown handler'ını tetikler, DB bağlantıları ve loglar düzgün kapanir).
  - `import signal` eklendi (main.py:4).
  - Yedek: `backend/main.py.bak_20261128_011245`
  - `py_compile`: MAIN_OK.
- [x] `backtest_engine.py` — funding backtest'inde `balance` ✅ DÜZELTİLDİ
  - `run_funding_backtest`: Pozisyon kapanırken `balance` önceki değeri kaybetmiyordu (`balance = margin + net` -> `balance = balance + margin + net`).
  - Döngü sonunda açık pozisyon varsa: margin geri eklenir, funding_income ve unrealized PnL balance'e eklenir.
  - Yedek: `backend/backtest_engine.py.bak_20261128_012708`
  - `py_compile`: BACKTEST_OK.
- [x] `strategies/asap.py` — kullanılmayan `_detect_side` / `_passes_filters` ✅ DÜZELTİLDİ
  - 73 satırlık ölü kod silindi (satır 294-366): `_detect_side` ve `_passes_filters` metodları.
  - Bu fonksiyonlar `evaluate` metodunda hiç çağrılmamıştı.
  - DEFAULTS içinde eksik parametreleri de olan (`trendNeutralPct`, `moveLookback`, `maxMoveLastHour`, `maxEmaDistance`, `rsiPeriod`, `rsiMaxBuy`, `rsiMinSell`, `rangeLookback`, `rangeMaxBuy`, `rangeMinSell`) çağrılsa bile çökerceldi.
  - Yedek: `backend/strategies/asap.py.bak_20261128_013144`
  - `py_compile`: ASAP_OK.

## 📌 Kural
- Her işlemden sonra kullanıcıya "🚀 Şimdi Ne Yapacaksın?" adımları verilecek.
- Kod değişikliğinden önce mutlaka zaman damgalı yedek alınacak.
