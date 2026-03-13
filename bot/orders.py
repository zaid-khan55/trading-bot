"""Order placement logic — sits between the client and CLI."""

from typing import Any, Dict, Optional

from .client import BinanceClient
from .logging_config import setup_logger

logger = setup_logger("trading_bot.orders")


def place_market_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
) -> Dict[str, Any]:
    """Place a MARKET order on Binance Futures Testnet."""
    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
    }
    logger.info(
        "Placing MARKET order | symbol=%s side=%s quantity=%s",
        symbol, side, quantity,
    )
    response = client.place_order(**params)
    logger.info("MARKET order placed | orderId=%s status=%s", response.get("orderId"), response.get("status"))
    return response


def place_limit_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
    price: float,
    time_in_force: str = "GTC",
) -> Dict[str, Any]:
    """Place a LIMIT order on Binance Futures Testnet."""
    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": time_in_force,
    }
    logger.info(
        "Placing LIMIT order | symbol=%s side=%s quantity=%s price=%s timeInForce=%s",
        symbol, side, quantity, price, time_in_force,
    )
    response = client.place_order(**params)
    logger.info("LIMIT order placed | orderId=%s status=%s", response.get("orderId"), response.get("status"))
    return response


def place_stop_market_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
    stop_price: float,
) -> Dict[str, Any]:
    """Place a STOP_MARKET order on Binance Futures Testnet (bonus order type)."""
    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP_MARKET",
        "quantity": quantity,
        "stopPrice": stop_price,
    }
    logger.info(
        "Placing STOP_MARKET order | symbol=%s side=%s quantity=%s stopPrice=%s",
        symbol, side, quantity, stop_price,
    )
    response = client.place_order(**params)
    logger.info(
        "STOP_MARKET order placed | orderId=%s status=%s",
        response.get("orderId"), response.get("status"),
    )
    return response


def format_order_response(response: Dict[str, Any]) -> str:
    """Return a human-readable summary of an order response."""
    lines = [
        "",
        "=" * 50,
        "  ORDER RESPONSE",
        "=" * 50,
        f"  Order ID    : {response.get('orderId', 'N/A')}",
        f"  Symbol      : {response.get('symbol', 'N/A')}",
        f"  Side        : {response.get('side', 'N/A')}",
        f"  Type        : {response.get('type', 'N/A')}",
        f"  Status      : {response.get('status', 'N/A')}",
        f"  Orig Qty    : {response.get('origQty', 'N/A')}",
        f"  Executed Qty: {response.get('executedQty', 'N/A')}",
        f"  Avg Price   : {response.get('avgPrice', 'N/A')}",
        f"  Price       : {response.get('price', 'N/A')}",
        f"  Time in Force: {response.get('timeInForce', 'N/A')}",
        "=" * 50,
    ]
    return "\n".join(lines)
