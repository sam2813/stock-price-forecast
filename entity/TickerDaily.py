from mongoengine import *
from pandas import Timestamp

from entity.TickerDetail import TickerDetail


class TickerDaily(DynamicDocument):
    tickerDetail: TickerDetail = ReferenceField(TickerDetail)
    date: Timestamp = DateTimeField(required=True)
    Open = DecimalField(required=True, precision=6)
    Close = DecimalField(required=True, precision=6)
    High = DecimalField(required=True, precision=6)
    Low = DecimalField(required=True, precision=6)
    Adj_Close = DecimalField(required=True, precision=6)
    Volume = LongField(required=True)
