from datetime import datetime

from mongoengine import *

from entity.Ticker import Ticker


class TickerDetail(Document):
    ticker: Ticker = ReferenceField(Ticker)
    updatedAt = DateTimeField(required=True, default=datetime.utcnow())
