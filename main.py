from simulator import MarketSimulator
from strategies import MovingAverageStrategy
import time

if __name__ == "__main__":
    market = MarketSimulator()
    strategy = MovingAverageStrategy(short_window=3, long_window=6)

    print("Starting autonomous trading bot simulation...\n")
    for i in range(30):  # 30 simulated time ticks
        market.tick()
        price = market.get_price()
        signal = strategy.update(price)
        print(f"[Tick {i+1:02}] Price: {price:.2f} | Signal: {signal}")
        time.sleep(0.2)
