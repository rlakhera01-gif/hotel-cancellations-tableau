# Hotel booking cancellations · Tableau dashboard

**Tableau development and portfolio maintenance · Rahul Lakhera**

Across **119,390 hotel bookings**, **37.0%** were canceled.

Among City Hotel bookings in the Groups segment made at least 91 days before arrival, the cancellation rate reached **78.3%**. A revenue manager can use this comparison to decide which reservations warrant closer review when forecasting occupancy.

[Tableau workbook](workbook/Hotel_Booking_Cancellations.twbx) · [Team Dash demo](https://hotel-booking-cancellations-rahul.onrender.com/) · [SQL analysis](analysis.sql) · [Shared Dash source](https://github.com/rlakhera01-gif/hotel-booking-cancellations-dash)

![Cancellation rates climb from 12.2% to 55.7% at the City Hotel and from 6.5% to 39.4% at the Resort Hotel](docs/lead-time.png)

*SQL analysis companion chart.* Both hotels show the same pattern, but their cancellation rates diverge most in the 91+ day group.

[Regenerate this chart](plot_rates.py) with Python and Matplotlib. The workbook contains the interactive views described below.

## Explore the workbook

Download the packaged workbook and open it in Tableau Desktop or Tableau Public desktop. The package contains a Hyper extract. Use the hotel filter to compare city and resort bookings across four views.

| Business question | View |
|---|---|
| When do cancellations rise? | Monthly cancellation trend by hotel |
| Which segments cancel most often? | Market segment ranking |
| How does advance booking relate to cancellations? | Lead time heatmap |
| Do higher daily rates coincide with more cancellations? | Median daily rate and cancellation rate scatterplot |

The separate Dash demo supports linked selections. Choose **City Hotel** and **91+ days** in the heatmap, then select **Groups** in the segment chart. Clear selections to return to the full sample.

## Reproduce the comparison

| Population | Bookings | Cancellations | Rate |
|---|---:|---:|---:|
| All bookings | 119,390 | 44,224 | 37.0% |
| City Hotel, Groups, lead time of 91+ days | 9,576 | 7,499 | 78.3% |

The difference is 41.3 percentage points. The narrower group is part of the overall total.

These are descriptive results. The selected bookings differ from the full dataset on several characteristics, so the comparison cannot isolate the effect of lead time.

From this directory, run the following with Python 3.10 or later.

```bash
python3 verify.py
```

To verify the 51 groups against the same data as the Dash app, place the [compressed CSV](https://github.com/rlakhera01-gif/hotel-booking-cancellations-dash/blob/main/data/hotel_bookings.csv.gz) alongside `verify.py` and run the optional check.

```bash
python3 verify.py hotel_bookings.csv.gz
```

The check reads the workbook structure, confirms that an extract is packaged and runs [the SQL query](analysis.sql) against [grouped counts](data/booking_groups.csv) in SQLite.

The weighted rate uses total cancellations divided by total bookings.

To compare every grouped count with the original source CSV, supply its path as an argument. Both plain and gzip-compressed CSVs are accepted.

## My contribution and project origin

I built and published the four-view Tableau dashboard for NJIT DS 650. I also refined the heatmap and scatterplot titles in the team's Dash application, published the repository and deployed it on Render.

Rajamanaswini Dhannayak, Bhargav Peddi and I developed the course project together. The [original Dash repository](https://github.com/bhargavpeddi/hotel-booking-cancellations-dash) records the shared implementation.

This portfolio edition contains the Tableau workbook and an additional SQL analysis. The workbook's original local CSV directory has been cleared. Its packaged extract is unchanged. The Dash application has its own repository and history.

## Data

Nuno Antonio, Ana de Almeida and Luis Nunes, [Hotel booking demand datasets](https://doi.org/10.1016/j.dib.2018.11.126), *Data in Brief* 22 (2019), 41–49. [Dataset copy](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The sample covers July 2015 through August 2017. For the SQL check, hotel, market segment and four lead-time ranges were used to aggregate booking counts and cancellation totals.
