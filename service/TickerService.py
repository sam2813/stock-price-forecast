# import pandas as pd
# import requests
# from mongoengine import *

from entity.Ticker import Ticker
from service.TickerDetailService import TickerDetailService

from util.MongodbStorage import Storage


# def get_all_tickers():
#     headers = {
#         'authority': 'api.nasdaq.com',
#         'accept': 'application/json, text/plain, */*',
#         'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36',
#         'origin': 'https://www.nasdaq.com',
#         'sec-fetch-site': 'same-site',
#         'sec-fetch-mode': 'cors',
#         'sec-fetch-dest': 'empty',
#         'referer': 'https://www.nasdaq.com/',
#         'accept-language': 'en-US,en;q=0.9',
#     }
#
#     params = (
#         ('tableonly', 'true'),
#         ('limit', '25'),
#         ('offset', '0'),
#         ('download', 'true'),
#     )
#
#     r = requests.get('https://api.nasdaq.com/api/screener/stocks', headers=headers, params=params)
#     data = r.json()['data']
#     df = pd.DataFrame(data['rows'], columns=data['headers'])
#     return df.symbol.tolist()


class TickerService:
    def __init__(self, filters: dict):
        # self.symbols = get_all_tickers()
        Storage()
        # for symbol in tickers.symbols:
        #     ticker = Ticker(symbol=symbol, exchange=Exchange.NASDAQ)
        self.symbols = {ticker.symbol: ticker for ticker in Ticker.objects(**filters)}

    def get_symbols(self):
        return list(self.symbols.keys())

    def get_ticker(self, symbol: str):
        return self.symbols.get(symbol)

    def get_ticker_detail(self, symbol: str):
        return TickerDetailService(self.symbols.get(symbol))

# filtr = {'exchange': Exchange.NASDAQ}
# tickers = TickerService(filtr)
# # print(tickers.get_symbols())
# # print(tickers.get_ticker('AAPL'))
# ticker_detail = tickers.get_ticker_detail('AAPL')
# # print(ticker_detail.ticker_info())
# filter = {
#     "start": "2015-01-15",
#     "end": "2023-01-15"
# }
# print(ticker_detail.ticker_history(filter))