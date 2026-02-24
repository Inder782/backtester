from ..core.strategy import Strategy
from ..execution.orders import Order , OrderSide


class BuyAndHoldStrategy(Strategy):
    """
    On the first bar , buy 10 shares of the first symbol and hold.
    """

    def __init__(self , params , universe , data_handler):
        super().__init__(params , universe , data_handler)
        self.symbol = universe[0]
        self.has_bought = False
    
    def on_bar(self, dt, market_data , portfolio):
        if self.has_bought:
            return []
    
        current_qty = portfolio.positions.get(self.symbol , 0 )
        
        if current_qty == 0 :
            self.has_bought = True
            return [Order(symbol = self.symbol , qty = 10 , side = OrderSide.BUY)]
        
        return []