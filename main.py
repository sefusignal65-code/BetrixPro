#!/usr/bin/env python3

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.bot import BetrixBot

if __name__ == "__main__":
    bot = BetrixBot()
    bot.run()
