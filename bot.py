#./venv/bin/python3
import tweepy
import random
import os
import json
from pathlib import path

def load_accounts():
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)
    return config["accounts"]