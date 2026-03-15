# Usage Examples for binance-trader
# Author: WUBOYUAN
# Contact: wuboyuan92@126.com

## Basic Usage

### Initialize Trader

```python
from binance_trader import BinanceTrader

# Using environment variables (recommended)
import os
os.environ['BINANCE_API_KEY'] = 'your_api_key'
os.environ['BINANCE_API_SECRET'] = 'your_api_secret'

trader = BinanceTrader(testnet=True)
```

### Check Balance

```python
balance = trader.get_balance()
for asset in balance['balances']:
    if float(asset['free']) > 0 or float(asset['locked']) > 0:
        print(f"{asset['asset']}: Free={asset['free']}, Locked={asset['locked']}")
```

### Market Orders

```python
# Buy 0.001 BTC at market price
order = trader.spot.buy_market('BTCUSDT', quantity=0.001)
print(f"Order ID: {order['orderId']}")
print(f"Status: {order['status']}")

# Sell 0.001 BTC at market price
order = trader.spot.sell_market('BTCUSDT', quantity=0.001)
```

### Limit Orders

```python
# Buy 0.001 BTC at $50,000
order = trader.spot.buy_limit('BTCUSDT', quantity=0.001, price=50000)

# Sell 0.001 BTC at $55,000
order = trader.spot.sell_limit('BTCUSDT', quantity=0.001, price=55000)
```

### Check Orders

```python
# Get all open orders
open_orders = trader.orders.get_all_open_orders()

# Get orders for specific symbol
btc_orders = trader.orders.get_all_open_orders('BTCUSDT')

# Check specific order
order = trader.orders.get_order('BTCUSDT', order_id=123456)
```

### Cancel Orders

```python
# Cancel specific order
trader.orders.cancel('BTCUSDT', order_id=123456)

# Cancel all orders for a symbol
trader.spot.cancel_all_orders('BTCUSDT')
```

## Market Data

### Get Price

```python
# Current price
price = trader.market.get_price('BTCUSDT')
print(f"BTC Price: {price['price']}")

# 24h statistics
stats = trader.market.get_24h_stats('BTCUSDT')
print(f"24h Change: {stats['priceChangePercent']}%")
print(f"24h High: {stats['highPrice']}")
print(f"24h Low: {stats['lowPrice']}")
print(f"24h Volume: {stats['volume']}")
```

### Order Book

```python
# Get order book
depth = trader.market.get_order_book('BTCUSDT', limit=10)

print("Bids:")
for bid in depth['bids'][:5]:
    print(f"  Price: {bid[0]}, Qty: {bid[1]}")

print("Asks:")
for ask in depth['asks'][:5]:
    print(f"  Price: {ask[0]}, Qty: {ask[1]}")
```

### Klines/Candlesticks

```python
# Get hourly candles
klines = trader.market.get_klines('BTCUSDT', interval='1h', limit=24)

for kline in klines:
    open_time = kline[0]
    open_price = kline[1]
    high_price = kline[2]
    low_price = kline[3]
    close_price = kline[4]
    volume = kline[5]
    print(f"Open: {open_price}, High: {high_price}, Low: {low_price}, Close: {close_price}")
```

## Futures Trading

### Set Leverage and Trade

```python
# Set 10x leverage
trader.futures.set_leverage('BTCUSDT', leverage=10)

# Open long position
order = trader.futures.open_long('BTCUSDT', quantity=0.01)

# Open short position
order = trader.futures.open_short('BTCUSDT', quantity=0.01)

# Get position
position = trader.futures.get_position('BTCUSDT')
print(f"Position Size: {position['positionAmt']}")
print(f"Entry Price: {position['entryPrice']}")
print(f"Unrealized PnL: {position['unRealizedProfit']}")

# Close position
order = trader.futures.close_position('BTCUSDT')
```

## Risk Management

### Calculate Position Size

```python
from binance_trader import BinanceTrader
from binance_trader.risk import RiskManager

trader = BinanceTrader()
risk = RiskManager(trader)

# Calculate position size for 2% risk with 5% stop loss
size = risk.calculate_position_size(
    symbol='BTCUSDT',
    risk_percent=2.0,
    stop_loss_percent=5.0
)
print(f"Recommended position size: ${size}")
```

### Place Order with Risk Management

```python
# Place order with automatic stop loss
result = risk.place_order_with_stop_loss(
    symbol='BTCUSDT',
    side='BUY',
    risk_percent=2.0,
    stop_loss_percent=5.0,
    take_profit_percent=10.0
)

print(f"Order: {result['main_order']}")
print(f"Stop Loss: {result['stop_loss_price']}")
print(f"Risk Amount: {result['risk_amount']}")
```

## WebSocket Streaming

### Real-time Price Updates

```python
from binance_trader import BinanceTrader
from binance_trader.stream import BinanceStream

trader = BinanceTrader()
stream = BinanceStream(trader)

# Define callback
def on_trade(data):
    print(f"Trade: {data['s']} - Price: {data['p']}, Qty: {data['q']}")

# Subscribe to BTCUSDT trades
stream.subscribe_trade('BTCUSDT', on_trade)

# Start streaming
stream.start()

# Keep running...
import time
time.sleep(60)

# Stop streaming
stream.stop()
```

### Real-time Klines

```python
def on_kline(data):
    k = data['k']
    print(f"Kline {k['i']}: Open={k['o']}, High={k['h']}, Low={k['l']}, Close={k['c']}")

stream.subscribe_kline('BTCUSDT', '1m', on_kline)
stream.start()
```

## CLI Usage

### Check Balance
```bash
binance-trader balance
```

### Get Price
```bash
binance-trader price BTCUSDT
```

### Place Market Order
```bash
# Buy
binance-trader buy BTCUSDT 0.001

# Sell
binance-trader sell BTCUSDT 0.001
```

### Place Limit Order
```bash
binance-trader buy BTCUSDT 0.001 --limit 50000
```

### List Orders
```bash
# All orders
binance-trader orders

# Specific symbol
binance-trader orders BTCUSDT
```

### Cancel Order
```bash
binance-trader cancel BTCUSDT 123456
```

### Use Testnet
```bash
binance-trader --testnet balance
```
