# What a forecaster is given

The keeper of the sealed reports fills one copy of this sheet for each case and hands over nothing else. No title, no report number, no author, no link, no name of a laboratory or an engine, no word on how other methods did. The forecaster has no path to this folder's list of reports, no web search, and answers from the sheet and from programs alone.

| Give | Example of the form, with invented values |
|---|---|
| Object and shape | ring 100.00 mm bore, 50.00 mm long, radial gap 0.200 mm in and 0.190 mm out; hole pattern: circle 3.0 mm, depth 2.0 mm, 60 percent open |
| Medium and its data | gas, 300 K at inlet, gas constant, viscosity, the law to use for density |
| Operating points | numbered, pressures in and out, speed, swirl at the inlet if it was measured |
| Known errors of size | what the maker measured, and how well |
| Wanted | quantity, unit, sign, place, for each numbered point |
| Gate | the largest miss that still counts as a hit, fixed before |
| Plain rival | the formula whose answer stands beside yours |

**What comes back:** one row for each point and quantity, middle and 95 percent band; program with version and hash; grid study; three sentences on what would make you wrong.

**After the lock,** `forecast_lock.py` stores it, the poster publishes it, and a program searches the forecaster's whole conversation and all its files for the report's number, words of its title, its authors and its measured values, digit by digit. One hit, and the case counts as calibration. The hits are published either way.

**A shape can give a report away.** The keeper notes what the forecaster may have recognised. The memory test comes first: the same points asked with no tools. When the answers beat the plain rival, the model has read this report before, and the case is calibration too.
