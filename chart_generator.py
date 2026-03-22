"""
Trading Chart Generator
Publication-ready financial charts with dark theme styling.

Usage:
    python chart_generator.py              # Generate all example charts
    python chart_generator.py --bar        # Bar chart only
    python chart_generator.py --waterfall  # Waterfall chart only
    python chart_generator.py --donut      # Donut chart only
    python chart_generator.py --timeline   # Timeline chart only
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os
import sys

# ── Theme Configuration ──
DARK_THEME = {
    'bg': '#0d1117',
    'card': '#161b22',
    'grid': '#21262d',
    'border': '#30363d',
    'text': '#e6edf3',
    'text_muted': '#8b949e',
    'accent_gold': '#f59e0b',
    'accent_blue': '#3b82f6',
    'accent_green': '#22c55e',
    'accent_red': '#ef4444',
    'accent_cyan': '#00d4aa',
    'accent_purple': '#a855f7',
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'examples')
DPI = 200
WATERMARK = '@YourHandle'


def apply_dark_theme(ax, theme=DARK_THEME):
    """Apply dark theme to a matplotlib axes."""
    ax.set_facecolor(theme['bg'])
    ax.tick_params(colors=theme['text'], labelsize=11)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_color(theme['border'])
    ax.spines['left'].set_color(theme['border'])
    ax.xaxis.grid(True, color=theme['grid'], linestyle='--', alpha=0.5)
    ax.yaxis.grid(True, color=theme['grid'], linestyle='--', alpha=0.5)
    ax.set_axisbelow(True)


def add_watermark(ax, text=WATERMARK, theme=DARK_THEME):
    """Add watermark to bottom-left of chart."""
    ax.text(0.02, 0.02, text, transform=ax.transAxes,
            ha='left', va='bottom', color=theme['text_muted'],
            fontsize=8, style='italic')


def save_chart(fig, filename, theme=DARK_THEME):
    """Save chart with dark background."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(path, dpi=DPI, bbox_inches='tight', facecolor=theme['bg'])
    plt.close(fig)
    print(f"  Saved: {path}")


# ═══════════════════════════════════════════════════
# Chart 1: Horizontal Bar Chart (Odds Comparison)
# ═══════════════════════════════════════════════════
def create_bar_chart(
    labels, values, title,
    ai_line=None, ai_label=None,
    colors=None, badge_text=None,
    filename='chart_bar.png'
):
    """Create a horizontal bar chart comparing odds/probabilities.

    Args:
        labels: List of category names
        values: List of percentage values
        title: Chart title
        ai_line: Optional vertical line for AI prediction
        ai_label: Label for AI line
        colors: Optional list of bar colors
        badge_text: Optional badge text (bottom-right)
        filename: Output filename
    """
    theme = DARK_THEME
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(theme['bg'])
    apply_dark_theme(ax, theme)

    if colors is None:
        colors = [theme['accent_gold']] + [theme['accent_blue']] * (len(labels) - 1)

    bars = ax.barh(labels[::-1], values[::-1], color=colors[::-1],
                   height=0.5, alpha=0.85)
    for bar, val in zip(bars, values[::-1]):
        if val > 0:
            ax.text(bar.get_width() + 1.5, bar.get_y() + bar.get_height() / 2,
                    f'{val}%', va='center', color=theme['text'],
                    fontsize=14, fontweight='bold')

    if ai_line is not None:
        ax.axvline(x=ai_line, color=theme['accent_cyan'], linestyle='--',
                   linewidth=2, alpha=0.7)
        label = ai_label or f'AI: {ai_line}%'
        ax.text(ai_line + 1, len(labels) - 0.5, label,
                color=theme['accent_cyan'], fontsize=12, fontweight='bold')

    if badge_text:
        props = dict(boxstyle='round,pad=0.4', facecolor=theme['card'],
                     edgecolor=theme['accent_gold'], linewidth=2)
        ax.text(0.98, 0.02, badge_text, transform=ax.transAxes,
                ha='right', va='bottom', fontsize=10,
                color=theme['accent_gold'], fontweight='bold', bbox=props)

    ax.set_xlabel('Probability (%)', color=theme['text_muted'], fontsize=12)
    ax.set_title(title, color=theme['text'], fontsize=16, fontweight='bold', pad=15)
    ax.set_xlim(0, max(values) + 15)
    add_watermark(ax, theme=theme)
    save_chart(fig, filename, theme)


# ═══════════════════════════════════════════════════
# Chart 2: Waterfall Chart (Factor Analysis)
# ═══════════════════════════════════════════════════
def create_waterfall_chart(
    base_value, factors, factor_labels,
    title='Factor Analysis',
    base_label='Market Odds',
    result_label='AI Verdict',
    filename='chart_waterfall.png'
):
    """Create a waterfall chart showing cumulative factor adjustments.

    Args:
        base_value: Starting value (e.g., market odds)
        factors: List of adjustment values (positive or negative)
        factor_labels: List of factor names
        title: Chart title
        base_label: Label for starting bar
        result_label: Label for final bar
        filename: Output filename
    """
    theme = DARK_THEME
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor(theme['bg'])
    apply_dark_theme(ax, theme)

    all_labels = [base_label] + factor_labels + [result_label]
    cumulative = [base_value]
    for f in factors:
        cumulative.append(cumulative[-1] + f)
    final_value = cumulative[-1]

    n = len(all_labels)
    x = np.arange(n)

    for i in range(n):
        if i == 0:
            ax.bar(x[i], cumulative[0], color=theme['accent_blue'],
                   width=0.6, alpha=0.9)
            ax.text(x[i], cumulative[0] + 1, f'{cumulative[0]:.0f}%',
                    ha='center', color=theme['text'], fontsize=12, fontweight='bold')
        elif i == n - 1:
            color = theme['accent_green'] if final_value > base_value else theme['accent_red']
            ax.bar(x[i], final_value, color=color, width=0.6, alpha=0.9)
            ax.text(x[i], final_value + 1, f'{final_value:.0f}%',
                    ha='center', color=theme['text'], fontsize=12, fontweight='bold')
        else:
            factor_val = factors[i - 1]
            bottom = cumulative[i - 1]
            color = theme['accent_green'] if factor_val >= 0 else theme['accent_red']
            ax.bar(x[i], factor_val, bottom=bottom, color=color,
                   width=0.6, alpha=0.8)
            sign = '+' if factor_val >= 0 else ''
            text_y = bottom + factor_val + (1 if factor_val >= 0 else -2.5)
            ax.text(x[i], text_y, f'{sign}{factor_val:.0f}%',
                    ha='center', color=color, fontsize=11, fontweight='bold')

    ax.set_xticks(x)
    ax.set_xticklabels(all_labels, rotation=30, ha='right', fontsize=10)
    ax.set_ylabel('Probability (%)', color=theme['text_muted'], fontsize=12)
    ax.set_title(title, color=theme['text'], fontsize=16, fontweight='bold', pad=15)
    add_watermark(ax, theme=theme)
    save_chart(fig, filename, theme)


# ═══════════════════════════════════════════════════
# Chart 3: Donut Chart (AI vs Market)
# ═══════════════════════════════════════════════════
def create_donut_chart(
    ai_value, market_value,
    title='AI vs Market',
    filename='chart_donut.png'
):
    """Create a donut chart comparing AI prediction vs market odds.

    Args:
        ai_value: AI predicted probability (%)
        market_value: Market odds (%)
        title: Chart title
        filename: Output filename
    """
    theme = DARK_THEME
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
    fig.patch.set_facecolor(theme['bg'])

    for ax, value, label, color in [
        (ax1, market_value, 'Market', theme['accent_blue']),
        (ax2, ai_value, 'AI Verdict', theme['accent_cyan']),
    ]:
        ax.set_facecolor(theme['bg'])
        sizes = [value, 100 - value]
        colors_d = [color, theme['grid']]
        wedges, _ = ax.pie(sizes, colors=colors_d, startangle=90,
                           wedgeprops=dict(width=0.35, edgecolor=theme['bg']))
        ax.text(0, 0, f'{value:.0f}%', ha='center', va='center',
                fontsize=28, fontweight='bold', color=theme['text'])
        ax.set_title(label, color=theme['text_muted'], fontsize=14,
                     fontweight='bold', pad=10)

    edge = ai_value - market_value
    sign = '+' if edge >= 0 else ''
    fig.suptitle(title, color=theme['text'], fontsize=16,
                 fontweight='bold', y=1.02)
    fig.text(0.5, -0.02, f'Edge: {sign}{edge:.1f}%',
             ha='center', fontsize=14, fontweight='bold',
             color=theme['accent_green'] if edge >= 0 else theme['accent_red'])
    fig.text(0.02, 0.02, WATERMARK, ha='left', va='bottom',
             color=theme['text_muted'], fontsize=8, style='italic')

    plt.tight_layout()
    save_chart(fig, filename, theme)


# ═══════════════════════════════════════════════════
# Chart 4: Timeline Chart (Price/Odds Over Time)
# ═══════════════════════════════════════════════════
def create_timeline_chart(
    dates, values,
    title='Price Timeline',
    ylabel='Price (%)',
    highlight_idx=None, highlight_label=None,
    ai_line=None, ai_label=None,
    filename='chart_timeline.png'
):
    """Create a timeline chart showing price/odds movement.

    Args:
        dates: List of date labels
        values: List of values
        title: Chart title
        ylabel: Y-axis label
        highlight_idx: Index to highlight with vertical line
        highlight_label: Label for highlight
        ai_line: Horizontal line for AI prediction
        ai_label: Label for AI line
        filename: Output filename
    """
    theme = DARK_THEME
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor(theme['bg'])
    apply_dark_theme(ax, theme)

    x = np.arange(len(dates))

    # Area fill
    ax.fill_between(x, values, alpha=0.15, color=theme['accent_blue'])
    ax.plot(x, values, color=theme['accent_blue'], linewidth=2.5,
            marker='o', markersize=4, markerfacecolor=theme['accent_cyan'])

    if highlight_idx is not None:
        ax.axvline(x=highlight_idx, color=theme['accent_gold'],
                   linestyle='--', linewidth=1.5, alpha=0.7)
        if highlight_label:
            ax.text(highlight_idx + 0.3, max(values) * 0.95, highlight_label,
                    color=theme['accent_gold'], fontsize=10, fontweight='bold')

    if ai_line is not None:
        ax.axhline(y=ai_line, color=theme['accent_cyan'],
                   linestyle='--', linewidth=2, alpha=0.7)
        label = ai_label or f'AI: {ai_line}%'
        ax.text(len(dates) - 1, ai_line + 1, label,
                color=theme['accent_cyan'], fontsize=11,
                fontweight='bold', ha='right')

    ax.set_xticks(x)
    ax.set_xticklabels(dates, rotation=45, ha='right', fontsize=9)
    ax.set_ylabel(ylabel, color=theme['text_muted'], fontsize=12)
    ax.set_title(title, color=theme['text'], fontsize=16, fontweight='bold', pad=15)
    add_watermark(ax, theme=theme)
    save_chart(fig, filename, theme)


# ═══════════════════════════════════════════════════
# Generate All Examples
# ═══════════════════════════════════════════════════
def generate_examples():
    """Generate all example charts."""
    print("\n  Generating example charts...\n")

    # Bar chart
    create_bar_chart(
        labels=['BTC', 'ETH', 'SOL', 'DOGE', 'Others'],
        values=[45, 28, 15, 8, 4],
        title='Crypto Market Dominance Forecast',
        ai_line=50, ai_label='AI: 50%',
        colors=['#f59e0b', '#3b82f6', '#a855f7', '#22c55e', '#6b7280'],
        badge_text='Based on 6-layer analysis',
    )

    # Waterfall
    create_waterfall_chart(
        base_value=33,
        factors=[+5, -3, +2, +8, -2, +4],
        factor_labels=[
            'Sentiment', 'Technical', 'Market\nOdds',
            'Fundamentals', 'Historical', 'SNS\nSentiment'
        ],
        title='6-Layer Probability Adjustment',
    )

    # Donut
    create_donut_chart(
        ai_value=47, market_value=33,
        title='Ceasefire Probability — AI vs Market',
    )

    # Timeline
    dates = ['Feb 1', 'Feb 8', 'Feb 15', 'Feb 22', 'Mar 1',
             'Mar 8', 'Mar 15', 'Mar 22']
    values = [15, 18, 22, 28, 25, 30, 35, 33]
    create_timeline_chart(
        dates=dates, values=values,
        title='Market Odds Timeline — 30 Day View',
        ylabel='YES Probability (%)',
        highlight_idx=5, highlight_label='Key Event',
        ai_line=42, ai_label='AI Forecast: 42%',
    )

    print("\n  All charts generated!\n")


if __name__ == '__main__':
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg == '--bar':
            create_bar_chart(['A', 'B', 'C'], [60, 30, 10], 'Example Bar')
        elif arg == '--waterfall':
            create_waterfall_chart(50, [+5, -3, +8], ['F1', 'F2', 'F3'])
        elif arg == '--donut':
            create_donut_chart(65, 55)
        elif arg == '--timeline':
            create_timeline_chart(['D1', 'D2', 'D3', 'D4'], [10, 20, 15, 25], 'Example')
        else:
            generate_examples()
    else:
        generate_examples()
