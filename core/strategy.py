class Strategy:
    """
    Base class that all user strategies must inherit fome. 
    The engine will call these methods during the backtest.
    """

    def __init__(self , params, universe, data_handler):
        """
        params : dict of strategy parameters,
        universe : list of symbols, 
        data_handler : objects used to access historical data
        """

        self.params = params
        self.universe = universe
        self.data = data_handler

    
    def on_start(self) :
        """ Called once before the backtest loop starts"""
        pass

    def on_bar(self , dt, marekt_data, portfolio):
        raise NotImplementedError("on_bar must be implemented by subclasses")
    
    def on_end(self):
        """Called once after the backtest loop finishes"""
        pass