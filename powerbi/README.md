# The Port River bridges in Power BI

The tables in `data/` load straight into Power BI Desktop (Get data, Text/CSV or JSON).

## The bridges on a map

1. Use the **Azure Maps** visual and add `data/bridges.geojson` as a **Reference layer** (Format, Reference layer,
   upload). Each line carries `status`, `kind`, `opened` and the clearances for the tooltips.
2. Colour by `status`: Opens, Fixed, Gone. The line geometry is OpenStreetMap data (ODbL): credit
   "© OpenStreetMap contributors" on the report page.

## Clearance at the tide

Load `data/clearances.csv` and draw a clustered bar chart: `bridge` on the axis, `at_low_m` and `at_high_m` as values.
The low figure is at chart datum (the lowest astronomical tide), the high at the highest astronomical tide, 2.8 m above it.

## Which boats pass

Load `data/vessels.csv`. A matrix with `boat_height_above_water_m` in rows, `tide` in columns and a bridge column as
values shows where a boat passes shut and where it needs the bridge opened.

## History as a timeline

Load `data/history/events.csv`. A table visual with `date`, `title` and `sources`, sorted by date, or a scatter chart
with `year` on the x axis.
