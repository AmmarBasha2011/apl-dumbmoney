"""مولّد تلقائياً — مكتبة dumbmoney لـ APL.

مكتبة dumbmoney للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dumbmoney، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUMBMONEY_FUNCS = {
    "دومبموني_باكتيستس_سينجل_اسيت_سينجل_اسيت_باكتيستير": "dumbmoney.backtests.single_asset.SingleAssetBacktester",
    "دومبموني_باكتيستس_سينجل_اسيت_سينجل_اسيت_باكتيستير_شغّل": "dumbmoney.backtests.single_asset.SingleAssetBacktester.run",
    "دومبموني_بلوتينج_ادابتيرس_ماكد_ادابتير_ماكد_إلى_سيريسبلوتس": "dumbmoney.plotting.adapters.macd_adapter.macd_to_seriesplots",
    "دومبموني_بلوتينج_بلوت": "dumbmoney.plotting.plot",
    "دومبموني_بلوتينج_بلوتلي_بلوتلي_بلوتير": "dumbmoney.plotting.plotly.PlotlyPlotter",
    "دومبموني_بلوتينج_بلوتلي_ينفير_وفديس_فروم_فهرس": "dumbmoney.plotting.plotly.infer_offdays_from_index",
    "دومبموني_بلوتينج_بلوتير_بلوت_كونتيكست": "dumbmoney.plotting.plotter.PlotContext",
    "دومبموني_بلوتينج_بلوتير_بلوتير": "dumbmoney.plotting.plotter.Plotter",
    "دومبموني_بلوتينج_بلوتير_بلوتير_بلوت": "dumbmoney.plotting.plotter.Plotter.plot",
    "دومبموني_بلوتينج_بلوتير_تشارت_نوع": "dumbmoney.plotting.plotter.ChartType",
    "دومبموني_بلوتينج_بلوتير_سيريس_بلوت": "dumbmoney.plotting.plotter.SeriesPlot",
    "دومبموني_بلوتينج_بلوتير_كولور": "dumbmoney.plotting.plotter.Color",
    "دومبموني_بلوتينج_بلوتير_ينديكاتور_إلى_سيريسبلوتس": "dumbmoney.plotting.plotter.indicator_to_seriesplots",
    "دومبموني_بلوتينج_مبلفينانك_MPL_فينانك_بلوتير": "dumbmoney.plotting.mplfinance.MPLFinancePlotter",
    "دومبموني_بلوتينج_مبلفينانك_MPL_فينانك_بلوتير_إنشاء_سيريس_بلوتس": "dumbmoney.plotting.mplfinance.MPLFinancePlotter.create_series_plots",
    "دومبموني_بوليسيس_بوليسي_بوسيتيون_بوليسي": "dumbmoney.policies.policy.PositionPolicy",
    "دومبموني_بوليسيس_بوليسي_بوسيتيون_بوليسي_تارجيت_بوسيتيون_بكت": "dumbmoney.policies.policy.PositionPolicy.target_position_pct",
    "دومبموني_بوليسيس_بوليسي_ديسيسيون_كونتيكست": "dumbmoney.policies.policy.DecisionContext",
    "دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_إعداد": "dumbmoney.policies.naive.LongFlatAllInConfig",
    "دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_بوليسي": "dumbmoney.policies.naive.LongFlatAllInPolicy",
    "دومبموني_بوليسيس_نيف_لونج_فلات_كل_ين_بوليسي_تارجيت_بوسيتيون_بكت": "dumbmoney.policies.naive.LongFlatAllInPolicy.target_position_pct",
    "دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي": "dumbmoney.strategies.strategy.Strategy",
    "دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_إعداد": "dumbmoney.strategies.strategy.StrategyConfig",
    "دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_إعداد_إلى_قاموس": "dumbmoney.strategies.strategy.StrategyConfig.to_dict",
    "دومبموني_ستراتيجيس_ستراتيجي_ستراتيجي_جينيرات_سيجنالس": "dumbmoney.strategies.strategy.Strategy.generate_signals",
    "دومبموني_ستراتيجيس_ما_كروس_MA_كروس_بارامس": "dumbmoney.strategies.ma_cross.MACrossParams",
    "دومبموني_ستراتيجيس_ما_كروس_MA_كروس_ستراتيجي": "dumbmoney.strategies.ma_cross.MACrossStrategy",
    "دومبموني_ستراتيجيس_ما_كروس_MA_كروس_ستراتيجي_جينيرات_سيجنالس": "dumbmoney.strategies.ma_cross.MACrossStrategy.generate_signals",
    "دومبموني_فيدس_اكشار_اكشار_فيد": "dumbmoney.feeds.akshare.AkshareFeed",
    "دومبموني_فيدس_اكشار_اكشار_فيد_جلب_ستوك_ديتيلس": "dumbmoney.feeds.akshare.AkshareFeed.get_stock_details",
    "دومبموني_فيدس_اكشار_اكشار_فيد_جلب_وهلكف": "dumbmoney.feeds.akshare.AkshareFeed.get_ohlcv",
    "دومبموني_فيدس_اكشار_اكشار_فيد_ماركيتس": "dumbmoney.feeds.akshare.AkshareFeed.markets",
    "دومبموني_فيدس_توشار_توشار_فيد": "dumbmoney.feeds.tushare.TushareFeed",
    "دومبموني_فيدس_توشار_توشار_فيد_جلب_ستوك_ديتيلس": "dumbmoney.feeds.tushare.TushareFeed.get_stock_details",
    "دومبموني_فيدس_توشار_توشار_فيد_جلب_وهلكف": "dumbmoney.feeds.tushare.TushareFeed.get_ohlcv",
    "دومبموني_فيدس_توشار_توشار_فيد_ماركيتس": "dumbmoney.feeds.tushare.TushareFeed.markets",
    "دومبموني_فيدس_جلب_ستوك_ديتيلس": "dumbmoney.feeds.get_stock_details",
    "دومبموني_فيدس_جلب_وهلكف": "dumbmoney.feeds.get_ohlcv",
    "دومبموني_فيدس_حمّل_وهلكف_فروم_كسف": "dumbmoney.feeds.load_ohlcv_from_csv",
    "دومبموني_فيدس_فيد_أساس_فيد": "dumbmoney.feeds.feed.BaseFeed",
    "دومبموني_فيدس_فيد_أساس_فيد_تشيك_سيمبول": "dumbmoney.feeds.feed.BaseFeed.check_symbol",
    "دومبموني_فيدس_فيد_أساس_فيد_جلب_ستوك_ديتيلس": "dumbmoney.feeds.feed.BaseFeed.get_stock_details",
    "دومبموني_فيدس_فيد_أساس_فيد_جلب_وهلكف": "dumbmoney.feeds.feed.BaseFeed.get_ohlcv",
    "دومبموني_فيدس_فيد_أساس_فيد_ماركيتس": "dumbmoney.feeds.feed.BaseFeed.markets",
    "دومبموني_فيدس_فيد_ستوك_ماركيت": "dumbmoney.feeds.feed.StockMarket",
    "دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك": "dumbmoney.feeds.feed_service.DataFeedService",
    "دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك_جلب_ستوك_ديتيلس": "dumbmoney.feeds.feed_service.DataFeedService.get_stock_details",
    "دومبموني_فيدس_فيد_سيرفيك_بيانات_فيد_سيرفيك_جلب_وهلكف": "dumbmoney.feeds.feed_service.DataFeedService.get_ohlcv",
    "دومبموني_فيدس_فيد_ينفير_ستوك_ماركيت": "dumbmoney.feeds.feed.infer_stock_market",
    "دومبموني_فيدس_ماسيف_ماسيف_فيد": "dumbmoney.feeds.massive.MassiveFeed",
    "دومبموني_فيدس_ماسيف_ماسيف_فيد_جلب_ستوك_ديتيلس": "dumbmoney.feeds.massive.MassiveFeed.get_stock_details",
    "دومبموني_فيدس_ماسيف_ماسيف_فيد_جلب_وهلكف": "dumbmoney.feeds.massive.MassiveFeed.get_ohlcv",
    "دومبموني_فيدس_ماسيف_ماسيف_فيد_ماركيتس": "dumbmoney.feeds.massive.MassiveFeed.markets",
    "دومبموني_فيدس_يكسبورت_وهلكف_إلى_كسف": "dumbmoney.feeds.export_ohlcv_to_csv",
    "دومبموني_كور_بورتفوليو_تراد": "dumbmoney.core.portfolio.Trade",
    "دومبموني_كور_بورتفوليو_سينجل_اسيت_بورتفوليو_حالة": "dumbmoney.core.portfolio.SingleAssetPortfolioState",
    "دومبموني_كور_بورتفوليو_وردير": "dumbmoney.core.portfolio.Order",
    "دومبموني_كور_بيانات_OHLCV_بيانات": "dumbmoney.core.data.OHLCVData",
    "دومبموني_كور_بيانات_نورماليز_وهلكف": "dumbmoney.core.data.normalize_ohlcv",
    "دومبموني_كور_ريسولتس_باكتيست_ميتريكس": "dumbmoney.core.results.BacktestMetrics",
    "دومبموني_كور_ريسولتس_باكتيست_نتيجة": "dumbmoney.core.results.BacktestResult",
    "دومبموني_كور_ستوك_ستوك_ديتيلس": "dumbmoney.core.stock.StockDetails",
    "دومبموني_كور_ستوك_ستوك_ديتيلس_ميرج": "dumbmoney.core.stock.StockDetails.merge",
    "دومبموني_كور_سيجنالس_سيجنال_فرام": "dumbmoney.core.signals.SignalFrame",
    "دومبموني_كور_سيجنالس_سيجنال_فرام_يمبتي_ليك": "dumbmoney.core.signals.SignalFrame.empty_like",
    "دومبموني_كور_سيجنالس_سيجنال_نوع": "dumbmoney.core.signals.SignalType",
    "دومبموني_ينديكاتورس_رسي_RSI": "dumbmoney.indicators.rsi.RSI",
    "دومبموني_ينديكاتورس_ماكد_MACD": "dumbmoney.indicators.macd.MACD",
    "دومبموني_ينديكاتورس_موفينج_متوسط_موفينج_متوسط": "dumbmoney.indicators.moving_average.MovingAverage",
    "دومبموني_ينديكاتورس_ينديكاتور_ينديكاتور": "dumbmoney.indicators.indicator.Indicator",
    "دومبموني_ينديكاتورس_ينديكاتور_ينديكاتور_كومبوت": "dumbmoney.indicators.indicator.Indicator.compute",
}

DUMBMONEY_CONSTS = {
    "دومبموني_بلوتينج_بلوتير_تشارت_نوع_BAR": "dumbmoney.plotting.plotter.ChartType.BAR",
    "دومبموني_بلوتينج_بلوتير_تشارت_نوع_LINE": "dumbmoney.plotting.plotter.ChartType.LINE",
    "دومبموني_بلوتينج_بلوتير_كولور_BLACK": "dumbmoney.plotting.plotter.Color.BLACK",
    "دومبموني_بلوتينج_بلوتير_كولور_BLUE": "dumbmoney.plotting.plotter.Color.BLUE",
    "دومبموني_بلوتينج_بلوتير_كولور_CYAN": "dumbmoney.plotting.plotter.Color.CYAN",
    "دومبموني_بلوتينج_بلوتير_كولور_GRAY": "dumbmoney.plotting.plotter.Color.GRAY",
    "دومبموني_بلوتينج_بلوتير_كولور_GREEN": "dumbmoney.plotting.plotter.Color.GREEN",
    "دومبموني_بلوتينج_بلوتير_كولور_NAVY": "dumbmoney.plotting.plotter.Color.NAVY",
    "دومبموني_بلوتينج_بلوتير_كولور_RED": "dumbmoney.plotting.plotter.Color.RED",
    "دومبموني_بلوتينج_بلوتير_كولور_WHITE": "dumbmoney.plotting.plotter.Color.WHITE",
    "دومبموني_بلوتينج_بلوتير_كولور_بوربل": "dumbmoney.plotting.plotter.Color.PURPLE",
    "دومبموني_بلوتينج_بلوتير_كولور_ماجينتا": "dumbmoney.plotting.plotter.Color.MAGENTA",
    "دومبموني_بلوتينج_بلوتير_كولور_ورانج": "dumbmoney.plotting.plotter.Color.ORANGE",
    "دومبموني_بلوتينج_بلوتير_كولور_يلو": "dumbmoney.plotting.plotter.Color.YELLOW",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_ETF_SH": "dumbmoney.feeds.feed.StockMarket.ETF_SH",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_ETF_SZ": "dumbmoney.feeds.feed.StockMarket.ETF_SZ",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_HK": "dumbmoney.feeds.feed.StockMarket.HK",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_KCB": "dumbmoney.feeds.feed.StockMarket.KCB",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_SH": "dumbmoney.feeds.feed.StockMarket.SH",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_SZ": "dumbmoney.feeds.feed.StockMarket.SZ",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_US": "dumbmoney.feeds.feed.StockMarket.US",
    "دومبموني_فيدس_فيد_ستوك_ماركيت_ونكنون": "dumbmoney.feeds.feed.StockMarket.UNKNOWN",
    "دومبموني_كور_سيجنالس_سيجنال_نوع_FLAT": "dumbmoney.core.signals.SignalType.FLAT",
    "دومبموني_كور_سيجنالس_سيجنال_نوع_LONG": "dumbmoney.core.signals.SignalType.LONG",
    "دومبموني_كور_سيجنالس_سيجنال_نوع_SHORT": "dumbmoney.core.signals.SignalType.SHORT",
}

IMPORT_MODULES = ['dumbmoney', 'dumbmoney.backtests.single_asset', 'dumbmoney.core.data', 'dumbmoney.core.portfolio', 'dumbmoney.core.results', 'dumbmoney.core.signals', 'dumbmoney.core.stock', 'dumbmoney.feeds', 'dumbmoney.feeds.akshare', 'dumbmoney.feeds.feed', 'dumbmoney.feeds.feed_service', 'dumbmoney.feeds.massive', 'dumbmoney.feeds.tushare', 'dumbmoney.indicators.indicator', 'dumbmoney.indicators.macd', 'dumbmoney.indicators.moving_average', 'dumbmoney.indicators.rsi', 'dumbmoney.plotting', 'dumbmoney.plotting.adapters.macd_adapter', 'dumbmoney.plotting.mplfinance', 'dumbmoney.plotting.plotly', 'dumbmoney.plotting.plotter', 'dumbmoney.policies.naive', 'dumbmoney.policies.policy', 'dumbmoney.strategies.ma_cross', 'dumbmoney.strategies.strategy']
IMPORT_CHECK = r"(?<![\w.])(?:dumbmoney)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUMBMONEY_HELP = [
    "# dumbmoney - مكتبة dumbmoney للغة APL",
]

_DUMBMONEY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dumbmoney_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUMBMONEY_CONSTS:
        return DUMBMONEY_CONSTS[word]
    if word in DUMBMONEY_FUNCS:
        return DUMBMONEY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUMBMONEY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUMBMONEY_TOKEN.sub(_dumbmoney_replace, text)
