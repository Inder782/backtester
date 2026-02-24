from enum import Enum

class OrderSide(Enum):
    BUY = 1 
    SELL = -1

class Order:
    """Simple market order"""

    def __init__(self,symbol:str ,qty:int , side : OrderSide):
        self.symbol = symbol
        self.qty = qty
        self.side = side