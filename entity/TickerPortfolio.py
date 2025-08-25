from mongoengine import *

from entity.TickerDetail import TickerDetail


class TickerPortfolio(DynamicDocument):
    tickerDetail: TickerDetail = ReferenceField(TickerDetail)