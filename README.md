# The Port River and its bridges

The bridges across the Port River at Port Adelaide, South Australia: what opens, how, and how much room is under each at
the tide, made in [Plotlay](https://www.getplotlay.com/showcase/port-river-bridges/).

- **Five bridges in 2.2 km.** From the Port River Expressway's road and rail bridges upstream past Birkenhead Bridge and
  Jervois Bridge to the Outer Harbor railway's bridge. Two earlier bridges, the 1859 Port Bridge and the 1878 Jervois
  swing bridge, are gone.
- **Three open.** The Tom 'Diver' Derrick (road) and Mary MacKillop (rail) bridges of 2008, one leaf each, a 30 m
  opening; Birkenhead Bridge of 1940, two leaves.
- **Clearance, shut.** Expressway bridges 11.4 m at chart datum and 8.6 m at the highest astronomical tide; Birkenhead
  Bridge 8.2 m and 5.4 m (SA Government). The highest astronomical tide is 2.8 m above chart datum at the bridges.
- **Jervois Bridge** swung open from 1878 to 1966 and was rebuilt fixed in 1969, because ships no longer needed the
  river above it.
- **History.** 15 dated events, each with its sources, in `data/history/`.

Open the [example in Plotlay](https://app.plotlay.io/?example=port-river-bridges) (no account needed): the bridges in
3D opening and shutting over the river in its channel, a boat 10 m tall waiting below the road bridge, the 1949 aerial photographs lined up on today's map, saved views and a narrated tour.

![At the highest tide a boat 10 m tall waits below the Tom 'Diver' Derrick Bridge, in Plotlay's 3D view](visuals/3d_tide_high.jpg)

## What is here

| Path | What |
|---|---|
| `data/bridges.csv`, `bridges.geojson` | Every bridge, past and present: opened, status, kind, what it carries, length, clearance, the story and its sources |
| `data/bridges_3d.json` | The bridges as drawn in Plotlay's 3D view (ends, deck, clearance, opening span) |
| `data/clearances.csv` | Clearance under each opening bridge at the lowest and highest tide |
| `data/vessels.csv` | Example boats 4 to 12 m tall against each opening bridge at three levels of the tide |
| `data/river_line.geojson` | The river's centre line from the Inner Harbour to Outer Harbor |
| `data/history/` | `events.csv` and `history.json` (one event a row with its sources), `facts.md` and `bridges_research.json` (every figure with its source and quote, and what could not be confirmed) |
| `data/maps/aerial1949.json` | The 1949 aerial photograph cuts and their corners |
| `data/numbers.json` | The headline numbers and labels |
| `python/port_river_bridges.ipynb` | Works the headline numbers out again from the files |
| `scripts/` | The scripts that made the tables (`vessels.mjs` runs Plotlay's own bridge engine) |
| `powerbi/README.md` | The same charts and map in Power BI |
| `visuals/` | Charts, map pictures and 3D views from the app |

## Read it carefully

- Clearances are the SA Government's figures at chart datum and the highest astronomical tide. One figure is given for
  both expressway bridges.
- Jervois Bridge and the rail bridge have no published clearance. They are drawn in 3D at an estimated height and left
  out of the clearance table and the boat check.
- Deck depths, ramps and the widths of bridges without a published width are drawn, not measured. Which bank each
  expressway bridge's leaf is hinged on is not in the sources.
- The gone bridges are drawn where Jervois Bridge stands at their recorded lengths; their exact lines are not known.
- In 3D the banks are drawn 3.5 m above chart datum everywhere, an estimate for the picture: the wharves' real heights
  vary and are not published. The boat is a picture of a boat 10 m tall, not a particular vessel.
- Not for navigation.

## Sources and licences

- Bridges: SA Government, Opening the Port River bridges; DTEI, Port River Expressway facts and FAQ (archived); SA History
  Hub (History Trust of South Australia); SA Memory (State Library of South Australia, archived); SA Heritage Places
  (Data.SA, CC BY 3.0 AU); ABC News. Each figure's source and quote is in `data/history/`.
- Tides and depths: Flinders Ports; Bureau of Meteorology, Outer Harbor gauge statistics (© Commonwealth of Australia).
- 1949 aerial photographs: Department for Environment and Water, Aerial Imagery Greater Adelaide 1949, Data.SA, CC BY 4.0.
- Bridge lines and the river line: © OpenStreetMap contributors, ODbL 1.0. Those geometries stay under the ODbL.

Code: MIT. Our tables: CC BY 4.0, except the OpenStreetMap geometry (ODbL). Credit Plotlay and the sources above.
Independent work, not endorsed by any of the agencies named.
