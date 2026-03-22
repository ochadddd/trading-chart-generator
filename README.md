# Trading Chart Generator

Publication-ready financial charts with dark theme styling. Designed for trading analysis, prediction markets, and social media posts.

## Chart Types

### Bar Chart — Odds Comparison
![Bar Chart](examples/chart_bar.png)

### Waterfall Chart — Factor Analysis
![Waterfall Chart](examples/chart_waterfall.png)

### Donut Chart — AI vs Market
![Donut Chart](examples/chart_donut.png)

### Timeline Chart — Price Movement
![Timeline Chart](examples/chart_timeline.png)

## Features

- Dark theme optimized for social media
- 200 DPI output (publication-ready)
- Watermark support
- Customizable colors and labels
- AI prediction overlays
- Zero config — works out of the box

## Quick Start

```bash
# Generate all example charts
python chart_generator.py

# Generate specific chart type
python chart_generator.py --bar
python chart_generator.py --waterfall
python chart_generator.py --donut
python chart_generator.py --timeline
```

## Usage in Your Code

```python
from chart_generator import create_waterfall_chart, create_donut_chart

# Waterfall: show how factors adjust a base probability
create_waterfall_chart(
    base_value=33,
    factors=[+5, -3, +2, +8, -2, +4],
    factor_labels=['Sentiment', 'Technical', 'Market', 'Fundamentals', 'Historical', 'SNS'],
    title='6-Layer Probability Adjustment',
    filename='my_waterfall.png'
)

# Donut: compare AI prediction vs market odds
create_donut_chart(
    ai_value=47,
    market_value=33,
    title='AI vs Market',
    filename='my_donut.png'
)
```

## Customization

Edit the `DARK_THEME` dict in `chart_generator.py` to change colors:

```python
DARK_THEME = {
    'bg': '#0d1117',
    'accent_gold': '#f59e0b',
    'accent_blue': '#3b82f6',
    'accent_green': '#22c55e',
    'accent_red': '#ef4444',
    ...
}
```

## Requirements

- Python 3.7+
- matplotlib
- numpy

```bash
pip install matplotlib numpy
```

## License

MIT
