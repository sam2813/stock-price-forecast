from mongoengine import *

from entity.Exchange import Exchange


class Ticker(Document):
    symbol = StringField(required=True, unique=True)
    exchange = EnumField(Exchange, required=True, default=Exchange.NASDAQ)
