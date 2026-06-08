"""Explain the parts of a time series decomposition.

Run with:
    python explain_decomposition.py
"""


def explain_time_series_decomposition():
    """Print a plain-English explanation of time series components."""
    explanation = """
Time series decomposition separates an observed sequence into simpler parts.
A common additive model writes it as:

    observed = level + trend + seasonality + residual

Level:
    The baseline value around which the series moves. If sales are usually
    around 1,000 units per month, that typical value is the level.

Trend:
    The long-term direction of the series. It shows whether the baseline is
    rising, falling, or staying mostly flat over time.

Seasonality:
    A repeating pattern at a known interval, such as higher retail sales every
    December, more website traffic on weekdays, or electricity demand rising
    every summer.

Residuals:
    The leftover variation after level, trend, and seasonality are removed.
    Residuals contain noise, unusual events, measurement error, and any pattern
    the model did not capture.

Why decomposition helps:
    It makes a time series easier to understand, visualize, forecast, and debug.
    Instead of asking why the whole line moved, you can ask whether the move came
    from the long-term trend, a seasonal cycle, or an unusual residual shock.
"""
    print(explanation.strip())


def simple_example():
    """Show a tiny illustrative decomposition with made-up monthly data."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    observed = [100, 108, 121, 129, 142, 148]

    # A simple straight-line trend for demonstration purposes.
    trend = [100, 110, 120, 130, 140, 150]

    # A repeating seasonal adjustment around the trend.
    seasonality = [0, -3, 2, -1, 3, -2]

    residuals = [actual - t - s for actual, t, s in zip(observed, trend, seasonality)]

    print("\nTiny additive example:")
    print("Month | Observed | Trend | Seasonality | Residual")
    print("------|----------|-------|-------------|---------")

    for month, actual, t, s, r in zip(months, observed, trend, seasonality, residuals):
        print(f"{month:5} | {actual:8} | {t:5} | {s:11} | {r:8}")

    print("\nEach row follows: observed = trend + seasonality + residual")


if __name__ == "__main__":
    explain_time_series_decomposition()
    simple_example()
