def summarize_prices(raw_items, skip_invalid=False):
    """Parse numeric price strings and return (min_price, max_price, avg_price)."""
    prices = []
    for item in raw_items:
        try:
            prices.append(float(item))
        except ValueError:
            if skip_invalid:
                continue
    avg_price = sum(prices) / len(prices)
    return (min(prices), max(prices), avg_price)
