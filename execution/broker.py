from .orders import OrderSide


class Broker:
    """
    Minimal broker: executes market orders at the close price, no costs.
    """

    def __init__(self, data_handler):
        self.data = data_handler

    def execute_orders(self, dt, orders):
        """
        Execute all orders at the close price.
        Returns a list of fills: (order, fill_price, cost)
        """
        fills = []
        for order in orders:
            price = self.data.get_price(order.symbol, dt)
            cost = 0.0  # no commission yet
            fills.append((order, price, cost))
        return fills

    # Compatibility alias: if something calls broker.execute(...)
    def execute(self, dt, orders):
        return self.execute_orders(dt, orders)