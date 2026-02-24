import pandas as pd


class CsvDataHandler:
    """
    Loads historical data for a single symbol from a CSV file.
    Exposes a simple interface for the backtest engine.
    """

    def __init__(self, csv_path: str, symbol: str):
        self.csv_path = csv_path
        self.symbol = symbol
        self.universe = [symbol]

        df = pd.read_csv(csv_path, parse_dates=["date"])
        df = df.set_index("date").sort_index()
        self._data = df
        self._dates = df.index

    def iter_dates(self):
        """Yield each timestamp in the dataset, in order."""
        for dt in self._dates:
            yield dt

    def get_bar(self, dt):
        """
        Return market data for this bar.
        Dict: { symbol: row (a pandas Series) }.
        """
        row = self._data.loc[dt]          # NOTE: .loc, not .iloc
        return {self.symbol: row}

    def get_price(self, symbol, dt):
        """Return the close price for the given symbol and time."""
        if symbol != self.symbol:
            raise ValueError(f"Unknown symbol: {symbol}")
        return float(self._data.loc[dt, "close"])   # NOTE: .loc, not .iloc