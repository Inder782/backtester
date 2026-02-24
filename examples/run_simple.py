import pandas as pd

from ..data.csv_handler import CsvDataHandler
from ..execution.broker import Broker
from ..portfolio.portfolio import Portfolio
from ..core.engine import BacktestEngine
from .simple_strategy import BuyAndHoldStrategy
from pathlib import Path   


def main():
    base_dir = Path(__file__).resolve().parents[1]
    data_path = base_dir / "data" / "APPL.csv"
    data = CsvDataHandler(csv_path=str(data_path), symbol="AAPL")
    broker = Broker(data_handler=data)
    portfolio = Portfolio(initial_capital=100_000)
    params = {}

    engine = BacktestEngine(
        strategy_cls=BuyAndHoldStrategy,
        params=params,
        data_handler=data,
        broker=broker,
        portfolio=portfolio,
    )
    history = engine.run()

    equity = pd.Series(
        [h["equity"] for h in history],
        index=[h["dt"] for h in history],
    )
    print(equity)
    print("Final equity:", equity.iloc[-1])


if __name__ == "__main__":
    main()