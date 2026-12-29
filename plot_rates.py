"""Generate the optional README chart from aggregate booking counts (requires matplotlib)."""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parent
LEAD = ['0-7', '8-30', '31-90', '91+']
HOTELS = ['City Hotel', 'Resort Hotel']


def chart():
    groups = defaultdict(lambda: [0, 0])
    with (ROOT / 'data/booking_groups.csv').open(newline='') as stream:
        for row in csv.DictReader(stream):
            totals = groups[row['hotel'], row['lead_time']]
            totals[0] += int(row['bookings'])
            totals[1] += int(row['canceled'])
    fig, ax = plt.subplots(figsize=(10, 4.65))
    fig.subplots_adjust(left=.08, right=.97, bottom=.19, top=.78)
    ink = '#152f47'
    fig.text(.08, .90, 'Bookings made further ahead had higher cancellation rates',
             fontsize=16.2, fontweight='bold', color=ink)
    fig.text(.08, .83, 'Share of bookings canceled, by hotel and days between booking and arrival',
             fontsize=11, color='#486177')
    for hotel, offset, color in zip(HOTELS, [-.18, .18], ['#235581', '#11817a']):
        series = [groups[hotel, key] for key in LEAD]
        rates = [c / n for n, c in series]
        bars = ax.bar([i + offset for i in range(4)], rates, .32, label=hotel, color=color)
        ax.bar_label(bars, labels=[f'{r:.1%}' for r in rates], padding=5, color=ink, fontsize=10)
    ax.set_xticks(range(4), [k.replace('-', '–') + ' days' for k in LEAD])
    ax.set_ylim(0, .66)
    ax.set_yticks([0, .2, .4, .6])
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.set_axisbelow(True)
    ax.grid(axis='y', color='#dee7ee')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, colors=ink, pad=7)
    ax.legend(loc="upper left", bbox_to_anchor=(0,1.03), ncols=2, frameon=False, labelcolor=ink, handlelength=1)
    fig.text(.08, .045, '119,390 bookings across two hotels in Portugal, July 2015 to August 2017. Data from Antonio et al.',
             fontsize=9.5, color='#486177')
    fig.savefig(ROOT / 'docs/lead-time.png', dpi=135, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    chart()
