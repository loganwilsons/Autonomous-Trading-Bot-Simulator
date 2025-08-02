import random
from collections import deque

class MarketSimulator:
    def __init__(self, seed=42):
        random.seed(seed)
        self.price = 100.0
        self.volatility = 1.0
        self.history = deque(maxlen=100)

    def tick(self):
        change = random.gauss(0, self.volatility)
        self.price += change
        self.price = max(self.price, 1)  # Price can't go negative
        self.history.append(self.price)

    def get_price(self):
        return self.price

    def get_history(self):
        return list(self.history)
