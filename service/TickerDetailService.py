from datetime import datetime
from threading import Thread

import pandas as pd
import yfinance as yf

from entity.Ticker import Ticker
from entity.TickerDaily import TickerDaily
from entity.TickerDetail import TickerDetail
from entity.TickerPortfolio import TickerPortfolio


def get_dict(tickerDaily: TickerDaily):
    return {"date": tickerDaily.date,
            "Open": tickerDaily.Open,
            "High": tickerDaily.High,
            "Low": tickerDaily.Low,
            "Close": tickerDaily.Close,
            "Adj Close": tickerDaily.Adj_Close,
            "Volume": tickerDaily.Volume}


def save_ticker_daily(tickerDetail: TickerDetail, df: pd.DataFrame):
    tickerDetail.save()
    [TickerDaily(tickerDetail=tickerDetail, date=k, **v).save()
     for k, v in df.rename({"Adj Close": "Adj_Close"}, axis=1).to_dict('index').items()]


class TickerDetailService:

    def __init__(self, ticker: Ticker):
        self.new = False
        self.ticker: yf.Ticker = yf.Ticker(ticker.symbol)
        tickerDetail: TickerDetail = TickerDetail.objects(ticker=ticker).first()
        if tickerDetail is None:
            tickerDetail = TickerDetail(ticker=ticker).save()
            self.new = True
        self.tickerDetail: TickerDetail = tickerDetail

    def ticker_info(self):
        info = TickerPortfolio.objects(tickerDetail=self.tickerDetail).first()
        if info is None:
            info = self.ticker.info
            if not self.new:
                self.tickerDetail.updatedAt = datetime.utcnow()
            TickerPortfolio(tickerDetail=self.tickerDetail, **info).save(cascade=True)
        return info

    # input template
    '''
    indexes: symbol indexes in list
    filters: different filters
    {
    "start": "YYYY-mm-dd",

    "end": "YYYY-mm-dd",

    # use "period" instead of start/end
    # valid periods: 1d,5d,1mo,3mo,6mo,1y,2y,5y,10y,ytd,max
    # (optional, default is '1mo')
    "period" = "ytd",

    # fetch data by interval (including intraday if period < 60 days)
    # valid intervals: 1m,2m,5m,15m,30m,60m,90m,1h,1d,5d,1wk,1mo,3mo
    # (optional, default is '1d')
    "interval" = "5d",

    # Whether to ignore timezone when aligning ticker data from 
    # different timezones. Default is False.
    "ignore_tz" = False,

    # group by ticker (to access via data['SPY'])
    # (optional, default is 'column')
    "group_by" = 'ticker',

    # adjust all OHLC automatically
    # (optional, default is False)
    "auto_adjust" = True,

    # attempt repair of missing data or currency mixups e.g. $/cents
    "repair" = False,

    # download pre/post regular market hours data
    # (optional, default is False)
    "prepost" = True,

    # use threads for mass downloading? (True/False/Integer)
    # (optional, default is True)
    "threads" = True,

    # proxy URL scheme use use when downloading?
    # (optional, default is None)
    "proxy" = None 
    }
    '''

    def ticker_history(self, filters: dict) -> pd.DataFrame:
        data: list = TickerDaily.objects(tickerDetail=self.tickerDetail,
                                         date__gte=filters.get("start"),
                                         date__lte=filters.get("end"))
        if data is None or len(data) == 0:
            if not self.new:
                self.tickerDetail.updatedAt = datetime.utcnow()
            df = yf.download(self.tickerDetail.ticker.symbol, period="max")
            Thread(target=save_ticker_daily, args=(self.tickerDetail, df)).start()
            return df.loc[filters.get("start"):filters.get("end")]
        else:
            return pd.DataFrame([get_dict(t) for t in data]).set_index('date')
