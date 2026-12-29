Last updated: 2026-12-08

# مكتبة dumbmoney للغة APL

مكتبة dumbmoney للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dumbmoney`.

## التثبيت

```
عمار مكتبة تحميل dumbmoney
```

أو من داخل مشروعك:

```apl
استورد dumbmoney
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dumbmoney`، فلازم تكون متسطبة:

```
pip install dumbmoney
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 71، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دومبموني_باكتيستس_سينجل_اسيت_سينجل_اسيت_باكتيستير` | `dumbmoney.backtests.single_asset.SingleAssetBacktester` | دالة |
| `دومبموني_باكتيستس_سينجل_اسيت_سينجل_اسيت_باكتيستير_شغّل` | `dumbmoney.backtests.single_asset.SingleAssetBacktester.run` | دالة |
| `دومبموني_بلوتينج_ادابتيرس_ماكد_ادابتير_ماكد_إلى_سيريسبلوتس` | `dumbmoney.plotting.adapters.macd_adapter.macd_to_seriesplots` | دالة |
| `دومبموني_بلوتينج_بلوت` | `dumbmoney.plotting.plot` | دالة |
| `دومبموني_بلوتينج_بلوتلي_بلوتلي_بلوتير` | `dumbmoney.plotting.plotly.PlotlyPlotter` | دالة |
| `دومبموني_بلوتينج_بلوتلي_ينفير_وفديس_فروم_فهرس` | `dumbmoney.plotting.plotly.infer_offdays_from_index` | دالة |
| `دومبموني_بلوتينج_بلوتير_بلوت_كونتيكست` | `dumbmoney.plotting.plotter.PlotContext` | دالة |
| `دومبموني_بلوتينج_بلوتير_بلوتير` | `dumbmoney.plotting.plotter.Plotter` | دالة |
| `دومبموني_بلوتينج_بلوتير_بلوتير_بلوت` | `dumbmoney.plotting.plotter.Plotter.plot` | دالة |
| `دومبموني_بلوتينج_بلوتير_تشارت_نوع` | `dumbmoney.plotting.plotter.ChartType` | دالة |
| `دومبموني_بلوتينج_بلوتير_سيريس_بلوت` | `dumbmoney.plotting.plotter.SeriesPlot` | دالة |
| `دومبموني_بلوتينج_بلوتير_كولور` | `dumbmoney.plotting.plotter.Color` | دالة |
| `دومبموني_بلوتينج_بلوتير_ينديكاتور_إلى_سيريسبلوتس` | `dumbmoney.plotting.plotter.indicator_to_seriesplots` | دالة |
| `دومبموني_بلوتينج_مبلفينانك_MPL_فينانك_بلوتير` | `dumbmoney.plotting.mplfinance.MPLFinancePlotter` | دالة |
| `دومبموني_بلوتينج_مبلفينانك_MPL_فينانك_بلوتير_إنشاء_سيريس_بلوتس` | `dumbmoney.plotting.mplfinance.MPLFinancePlotter.create_series_plots` | دالة |
| `دومبموني_بوليسيس_بوليسي_بوسيتيون_بوليسي` | `dumbmoney.policies.policy.PositionPolicy` | دالة |
| `دومبموني_بوليسيس_بوليسي_بوسيتيون_بوليسي_تارجيت_بوسيتيون_بكت` | `dumbmoney.policies.policy.PositionPolicy.target_position_pct` | دالة |
| `دومبموني_بوليسيس_بوليسي_ديسيسيون_كونتيكست` | `dumbmoney.policies.policy.DecisionContext` | دالة |
| `دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_إعداد` | `dumbmoney.policies.naive.LongFlatAllInConfig` | دالة |
| `دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_بوليسي` | `dumbmoney.policies.naive.LongFlatAllInPolicy` | دالة |
| `دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_بوليسي_تارجيت_بوسيتيون_بكت` | `dumbmoney.policies.naive.LongFlatAllInPolicy.target_position_pct` | دالة |
| `دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي` | `dumbmoney.strategies.strategy.Strategy` | دالة |
| `دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_إعداد` | `dumbmoney.strategies.strategy.StrategyConfig` | دالة |
| `دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_إعداد_إلى_قاموس` | `dumbmoney.strategies.strategy.StrategyConfig.to_dict` | دالة |
| `دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_جينيرات_سيجنالس` | `dumbmoney.strategies.strategy.Strategy.generate_signals` | دالة |
| `دومبموني_ستراتيجيس_ما_كروس_MA_كروس_بارامس` | `dumbmoney.strategies.ma_cross.MACrossParams` | دالة |
| `دومبموني_ستراتيجيس_ما_كروس_MA_كروس_ستراتيجي` | `dumbmoney.strategies.ma_cross.MACrossStrategy` | دالة |
| `دومبموني_ستراتيجيس_ما_كروس_MA_كروس_ستراتيجي_جينيرات_سيجنالس` | `dumbmoney.strategies.ma_cross.MACrossStrategy.generate_signals` | دالة |
| `دومبموني_فيدس_اكشار_اكشار_فيد` | `dumbmoney.feeds.akshare.AkshareFeed` | دالة |
| `دومبموني_فيدس_اكشار_اكشار_فيد_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.akshare.AkshareFeed.get_stock_details` | دالة |
| `دومبموني_فيدس_اكشار_اكشار_فيد_جلب_وهلكف` | `dumbmoney.feeds.akshare.AkshareFeed.get_ohlcv` | دالة |
| `دومبموني_فيدس_اكشار_اكشار_فيد_ماركيتس` | `dumbmoney.feeds.akshare.AkshareFeed.markets` | دالة |
| `دومبموني_فيدس_توشار_توشار_فيد` | `dumbmoney.feeds.tushare.TushareFeed` | دالة |
| `دومبموني_فيدس_توشار_توشار_فيد_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.tushare.TushareFeed.get_stock_details` | دالة |
| `دومبموني_فيدس_توشار_توشار_فيد_جلب_وهلكف` | `dumbmoney.feeds.tushare.TushareFeed.get_ohlcv` | دالة |
| `دومبموني_فيدس_توشار_توشار_فيد_ماركيتس` | `dumbmoney.feeds.tushare.TushareFeed.markets` | دالة |
| `دومبموني_فيدس_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.get_stock_details` | دالة |
| `دومبموني_فيدس_جلب_وهلكف` | `dumbmoney.feeds.get_ohlcv` | دالة |
| `دومبموني_فيدس_حمّل_وهلكف_فروم_كسف` | `dumbmoney.feeds.load_ohlcv_from_csv` | دالة |
| `دومبموني_فيدس_فيد_أساس_فيد` | `dumbmoney.feeds.feed.BaseFeed` | دالة |
| `دومبموني_فيدس_فيد_أساس_فيد_تشيك_سيمبول` | `dumbmoney.feeds.feed.BaseFeed.check_symbol` | دالة |
| `دومبموني_فيدس_فيد_أساس_فيد_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.feed.BaseFeed.get_stock_details` | دالة |
| `دومبموني_فيدس_فيد_أساس_فيد_جلب_وهلكف` | `dumbmoney.feeds.feed.BaseFeed.get_ohlcv` | دالة |
| `دومبموني_فيدس_فيد_أساس_فيد_ماركيتس` | `dumbmoney.feeds.feed.BaseFeed.markets` | دالة |
| `دومبموني_فيدس_فيد_ستوك_ماركيت` | `dumbmoney.feeds.feed.StockMarket` | دالة |
| `دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك` | `dumbmoney.feeds.feed_service.DataFeedService` | دالة |
| `دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.feed_service.DataFeedService.get_stock_details` | دالة |
| `دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك_جلب_وهلكف` | `dumbmoney.feeds.feed_service.DataFeedService.get_ohlcv` | دالة |
| `دومبموني_فيدس_فيد_ينفير_ستوك_ماركيت` | `dumbmoney.feeds.feed.infer_stock_market` | دالة |
| `دومبموني_فيدس_ماسيف_ماسيف_فيد` | `dumbmoney.feeds.massive.MassiveFeed` | دالة |
| `دومبموني_فيدس_ماسيف_ماسيف_فيد_جلب_ستوك_ديتيلس` | `dumbmoney.feeds.massive.MassiveFeed.get_stock_details` | دالة |
| `دومبموني_فيدس_ماسيف_ماسيف_فيد_جلب_وهلكف` | `dumbmoney.feeds.massive.MassiveFeed.get_ohlcv` | دالة |
| `دومبموني_فيدس_ماسيف_ماسيف_فيد_ماركيتس` | `dumbmoney.feeds.massive.MassiveFeed.markets` | دالة |
| `دومبموني_فيدس_يكسبورت_وهلكف_إلى_كسف` | `dumbmoney.feeds.export_ohlcv_to_csv` | دالة |
| `دومبموني_كور_بورتفوليو_تراد` | `dumbmoney.core.portfolio.Trade` | دالة |
| `دومبموني_كور_بورتفوليو_سينجل_اسيت_بورتفوليو_حالة` | `dumbmoney.core.portfolio.SingleAssetPortfolioState` | دالة |
| `دومبموني_كور_بورتفوليو_وردير` | `dumbmoney.core.portfolio.Order` | دالة |
| `دومبموني_كور_بيانات_OHLCV_بيانات` | `dumbmoney.core.data.OHLCVData` | دالة |
| `دومبموني_كور_بيانات_نورماليز_وهلكف` | `dumbmoney.core.data.normalize_ohlcv` | دالة |
| `دومبموني_كور_ريسولتس_باكتيست_ميتريكس` | `dumbmoney.core.results.BacktestMetrics` | دالة |
| `دومبموني_كور_ريسولتس_باكتيست_نتيجة` | `dumbmoney.core.results.BacktestResult` | دالة |
| `دومبموني_كور_ستوك_ستوك_ديتيلس` | `dumbmoney.core.stock.StockDetails` | دالة |
| `دومبموني_كور_ستوك_ستوك_ديتيلس_ميرج` | `dumbmoney.core.stock.StockDetails.merge` | دالة |
| `دومبموني_كور_سيجنالس_سيجنال_فرام` | `dumbmoney.core.signals.SignalFrame` | دالة |
| `دومبموني_كور_سيجنالس_سيجنال_فرام_يمبتي_ليك` | `dumbmoney.core.signals.SignalFrame.empty_like` | دالة |
| `دومبموني_كور_سيجنالس_سيجنال_نوع` | `dumbmoney.core.signals.SignalType` | دالة |
| `دومبموني_ينديكاتورس_رسي_RSI` | `dumbmoney.indicators.rsi.RSI` | دالة |
| `دومبموني_ينديكاتورس_ماكد_MACD` | `dumbmoney.indicators.macd.MACD` | دالة |
| `دومبموني_ينديكاتورس_موفينج_متوسط_موفينج_متوسط` | `dumbmoney.indicators.moving_average.MovingAverage` | دالة |
| `دومبموني_ينديكاتورس_ينديكاتور_ينديكاتور` | `dumbmoney.indicators.indicator.Indicator` | دالة |
| `دومبموني_ينديكاتورس_ينديكاتور_ينديكاتور_كومبوت` | `dumbmoney.indicators.indicator.Indicator.compute` | دالة |
| `دومبموني_بلوتينج_بلوتير_تشارت_نوع_BAR` | `dumbmoney.plotting.plotter.ChartType.BAR` | ثابت |
| `دومبموني_بلوتينج_بلوتير_تشارت_نوع_LINE` | `dumbmoney.plotting.plotter.ChartType.LINE` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_BLACK` | `dumbmoney.plotting.plotter.Color.BLACK` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_BLUE` | `dumbmoney.plotting.plotter.Color.BLUE` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_CYAN` | `dumbmoney.plotting.plotter.Color.CYAN` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_GRAY` | `dumbmoney.plotting.plotter.Color.GRAY` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_GREEN` | `dumbmoney.plotting.plotter.Color.GREEN` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_NAVY` | `dumbmoney.plotting.plotter.Color.NAVY` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_RED` | `dumbmoney.plotting.plotter.Color.RED` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_WHITE` | `dumbmoney.plotting.plotter.Color.WHITE` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_بوربل` | `dumbmoney.plotting.plotter.Color.PURPLE` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_ماجينتا` | `dumbmoney.plotting.plotter.Color.MAGENTA` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_ورانج` | `dumbmoney.plotting.plotter.Color.ORANGE` | ثابت |
| `دومبموني_بلوتينج_بلوتير_كولور_يلو` | `dumbmoney.plotting.plotter.Color.YELLOW` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_ETF_SH` | `dumbmoney.feeds.feed.StockMarket.ETF_SH` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_ETF_SZ` | `dumbmoney.feeds.feed.StockMarket.ETF_SZ` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_HK` | `dumbmoney.feeds.feed.StockMarket.HK` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_KCB` | `dumbmoney.feeds.feed.StockMarket.KCB` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_SH` | `dumbmoney.feeds.feed.StockMarket.SH` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_SZ` | `dumbmoney.feeds.feed.StockMarket.SZ` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_US` | `dumbmoney.feeds.feed.StockMarket.US` | ثابت |
| `دومبموني_فيدس_فيد_ستوك_ماركيت_ونكنون` | `dumbmoney.feeds.feed.StockMarket.UNKNOWN` | ثابت |
| `دومبموني_كور_سيجنالس_سيجنال_نوع_FLAT` | `dumbmoney.core.signals.SignalType.FLAT` | ثابت |
| `دومبموني_كور_سيجنالس_سيجنال_نوع_LONG` | `dumbmoney.core.signals.SignalType.LONG` | ثابت |
| `دومبموني_كور_سيجنالس_سيجنال_نوع_SHORT` | `dumbmoney.core.signals.SignalType.SHORT` | ثابت |
