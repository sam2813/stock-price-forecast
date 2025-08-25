import json

import certifi
from mongoengine import *
from pymongo import monitoring
from pymongo.server_api import ServerApi

from util.CommandLogger import CommandLogger


class Storage:

    def __init__(self):
        # Opening JSON file
        """
        {
          "username": <username>,
          "password": <password>,
          "host": <url>
        }
        """
        with open('../DSAC-FA-MVP-Configuration.json') as json_file:
            self.config: dict = json.load(json_file)
        monitoring.register(CommandLogger())
        self.config["tlsCAFile"] = certifi.where()
        self.config["server_api"] = ServerApi('1')
        connect(**self.config)

# Accessing Mongo database using credentials
# client = mongo.MongoClient(config.get('host'), **config.get('credentials'))
#
# print(client["symbol"])
