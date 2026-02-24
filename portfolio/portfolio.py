from ..execution.orders import OrderSide


class Portfolio:
    """
    Tracks cash, positions, and equity over time.
    """

    def __init__(self, initial_capital: float):
        self.cash = float(initial_capital)
        self.positions = {}   # symbol -> quantity

    def apply_fills(self, dt, fills):
        from ..execution.orders import Order  # optional type clarity

        for order, price, cost in fills:
            direction = 1 if order.side == OrderSide.BUY else -1
            trade_value = price * order.qty * direction

            self.cash -= trade_value
            self.cash -= cost

            self.positions[order.symbol] = (
                self.positions.get(order.symbol, 0) + order.qty * direction
            )

    def snapshot(self, dt, data_handler):
        equity = self.cash
        for symbol, qty in self.positions.items():
            price = data_handler.get_price(symbol, dt)
            equity += qty * price

        return {
            "dt": dt,
            "cash": self.cash,
            "equity": equity,
            "positions": dict(self.positions),
        }