from .strategy import Strategy


class BacktestEngine:
    def __init__(self, strategy_cls, params, data_handler, broker, portfolio):
        self.strategy = strategy_cls(params, data_handler.universe, data_handler)
        self.data = data_handler
        self.broker = broker
        self.portfolio = portfolio
        self.history = []

    def run(self):
        self.strategy.on_start()

        for dt in self.data.iter_dates():
            market_data = self.data.get_bar(dt)
            orders = self.strategy.on_bar(dt, market_data, self.portfolio) or []

            fills = self.broker.execute_orders(dt, orders)  # <- this

            self.portfolio.apply_fills(dt, fills)
            snapshot = self.portfolio.snapshot(dt, self.data)
            self.history.append(snapshot)

        self.strategy.on_end()
        return self.history