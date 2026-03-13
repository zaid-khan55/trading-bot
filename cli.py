"""CLI entry point for the Binance Futures Testnet trading bot."""

import argparse
import os
import sys

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import setup_logger
from bot.orders import (
    format_order_response,
    place_limit_order,
    place_market_order,
    place_stop_market_order,
)
from bot.validators import (
    ValidationError,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_stop_price,
    validate_symbol,
)

logger = setup_logger("trading_bot.cli")


# ------------------------------------------------------------------ #
#  Argument parsing                                                    #
# ------------------------------------------------------------------ #

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Place orders on Binance Futures Testnet (USDT-M)",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01\n"
            "  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 3000\n"
            "  python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --stop-price 58000\n"
        ),
    )
    parser.add_argument("--symbol",     required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",       required=True, help="BUY or SELL")
    parser.add_argument("--type",       required=True, dest="order_type",
                        help="MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity",   required=True, help="Order quantity (base asset)")
    parser.add_argument("--price",      required=False, help="Limit price (required for LIMIT orders)")
    parser.add_argument("--stop-price", required=False, dest="stop_price",
                        help="Stop price (required for STOP_MARKET orders)")
    parser.add_argument("--api-key",    default=os.getenv("BINANCE_API_KEY"),
                        help="Binance API key (or set BINANCE_API_KEY env var)")
    parser.add_argument("--api-secret", default=os.getenv("BINANCE_API_SECRET"),
                        help="Binance API secret (or set BINANCE_API_SECRET env var)")
    return parser


# ------------------------------------------------------------------ #
#  Main                                                                #
# ------------------------------------------------------------------ #

def main():
    parser = build_parser()
    args = parser.parse_args()

    # --- Validate credentials ---
    if not args.api_key or not args.api_secret:
        parser.error(
            "API credentials missing. Supply --api-key / --api-secret or set "
            "BINANCE_API_KEY / BINANCE_API_SECRET environment variables."
        )

    # --- Validate inputs ---
    try:
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity   = validate_quantity(args.quantity)

        price      = None
        stop_price = None

        if order_type == "LIMIT":
            if not args.price:
                parser.error("--price is required for LIMIT orders.")
            price = validate_price(args.price)

        if order_type == "STOP_MARKET":
            if not args.stop_price:
                parser.error("--stop-price is required for STOP_MARKET orders.")
            stop_price = validate_stop_price(args.stop_price)

    except ValidationError as exc:
        logger.error("Validation failed: %s", exc)
        print(f"\n[ERROR] {exc}\n")
        sys.exit(1)

    # --- Print request summary ---
    print("\n" + "=" * 50)
    print("  ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("=" * 50)

    logger.info(
        "Order request | symbol=%s side=%s type=%s quantity=%s price=%s stop_price=%s",
        symbol, side, order_type, quantity, price, stop_price,
    )

    # --- Place order ---
    client = BinanceClient(api_key=args.api_key, api_secret=args.api_secret)

    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_MARKET":
            response = place_stop_market_order(client, symbol, side, quantity, stop_price)

    except BinanceClientError as exc:
        logger.error("API error: code=%s message=%s", exc.code, exc.message)
        print(f"\n[FAILURE] Binance API error ({exc.code}): {exc.message}\n")
        sys.exit(1)
    except ConnectionError as exc:
        logger.error("Connection error: %s", exc)
        print(f"\n[FAILURE] Network error: {exc}\n")
        sys.exit(1)
    except TimeoutError as exc:
        logger.error("Timeout: %s", exc)
        print(f"\n[FAILURE] Request timed out: {exc}\n")
        sys.exit(1)
    except Exception as exc:
        logger.exception("Unexpected error: %s", exc)
        print(f"\n[FAILURE] Unexpected error: {exc}\n")
        sys.exit(1)

    # --- Print response ---
    print(format_order_response(response))
    print("\n[SUCCESS] Order placed successfully!\n")
    logger.info("Order completed successfully | orderId=%s", response.get("orderId"))


if __name__ == "__main__":
    main()
