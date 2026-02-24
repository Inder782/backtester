# Backtester – Minimal Institutional-Style Backtesting Framework

Backtester is a small, educational backtesting engine inspired by institutional research platforms.  
It is **not** a single strategy; it is a reusable framework for testing many systematic trading ideas.

---

## Key Features (Current & Planned)

**Current:**

- Event-driven backtest loop (`BacktestEngine`)
- Strategy base class (`Strategy`) with a simple interface:
  - `on_start`, `on_bar`, `on_end`
- CSV-based historical data loader (`CsvDataHandler`)
- Execution layer:
  - Market orders (`Order`, `OrderSide`)
  - Simple broker that fills at close price
- Portfolio accounting:
  - Cash and positions tracking
  - Equity curve snapshots

**Planned / Extensions:**

- Slippage and commission models
- Performance metrics:
  - Returns, Sharpe, Sortino, Calmar, max drawdown, CAGR
- Signal/indicator module (SMA, EMA, RSI, etc.)
- Parameter grid search
- Walk-forward optimization
- Result storage (SQLite/Postgres) and strategy comparison
- CLI interface for running backtests from config files

---

## Project Structure

```text
backtester/
  core/          # Backtest engine, strategy base class
  data/          # Data handlers (CSV loader, etc.)
  execution/     # Orders, broker, (later: slippage, commission)
  portfolio/     # Portfolio and accounting logic
  analytics/     # (planned) Metrics and reporting
  research/      # (planned) Grid search, walk-forward
  examples/      # Example strategies and scripts
```
