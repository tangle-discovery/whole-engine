# What is not ours

The two licences at the top of this repository cover what was made in this work. What is listed here was made by others and keeps its own terms.

## Data that is copied here

| File | Whose | Terms |
|---|---|---|
| `engine/data/Methane.json`, `engine/data/Oxygen.json` | fluid files of [CoolProp](https://github.com/CoolProp/CoolProp), by Ian H. Bell and other CoolProp developers. They hold the equation of state for methane by Setzmann and Wagner (1991) and the one for oxygen by Schmidt and Wagner (1985) with Stewart and others (1991) | MIT, [licenses/CoolProp-LICENSE.txt](licenses/CoolProp-LICENSE.txt) |
| `engine/data/gases.csv` | the coefficients of ten gases, taken from `data/gri30.yaml` of [Cantera](https://github.com/Cantera/cantera) and laid out as a table. They are those of [GRI-Mech 3.0](http://combustion.berkeley.edu/gri-mech/version30/text30.html) by Gregory P. Smith, David M. Golden, Michael Frenklach, Nigel W. Moriarty, Boris Eiteneer, Mikhail Goldenberg, C. Thomas Bowman, Ronald K. Hanson, Soonho Song, William C. Gardiner Jr., Vitali V. Lissianski and Zhiwei Qin | BSD-3-Clause, [licenses/Cantera-License.txt](licenses/Cantera-License.txt) |

| `engine/sheets/seal-rings.md`, `engine/sheets/seal-rings.sealed` | hole patterns and test points of thirteen seal rings, read from the printed tables of a NASA contractor report. It is row B2 of the list in [engine/SIMULATION-AND-PROOF.md](engine/SIMULATION-AND-PROOF.md), section 7. The measured results are in the second file and stay locked until a forecast is public. The sheet's text and the plain formula's values are ours | NASA's server lists the report as public, use permitted. Numbers were read, no page or figure is copied |

## Data that is calculated here from the work of others

`engine/data/methane-transport.csv` is made by `engine/methane_table.py`. The conductivity follows Friend, Ely and Ingham (1989) in the way [CoolProp](https://github.com/CoolProp/CoolProp) writes it, under the same MIT licence. The viscosity has the form of Quiñones-Cisneros and Deiters (2006), with coefficients of our own that were fitted to values read from the [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/fluid/). The tables of the WebBook are not copied here.

## The engine by Engine Teams

The [full-flow engine by Engine Teams](https://disco.tangle.tools/posts/0616395cf8b34e8f35e0bac9c4dbc22c) is the parent of this one. Its operating point and many first shapes went into the tables, and the texts say where. In `engine/parts.csv` the column `shape_published` marks the 112 kinds whose first shape stands in the model of the parent. Engine Teams opened it under `MIT OR Apache-2.0`, the same licences as here: [engine-full-flow](https://github.com/tangle-discovery/engine-full-flow).

## Programs you install yourself

None of them is copied here. `engine/check.py` and some of the section programs use [NumPy](https://numpy.org/). The briefs name programs for the solids, the flow and the pictures, each with its licence, in [engine/CAD-AND-PICTURE.md](engine/CAD-AND-PICTURE.md) and [engine/SIMULATION-AND-PROOF.md](engine/SIMULATION-AND-PROOF.md).

## Published sources

Numbers, formulas and links were taken from papers, standards and reports of NASA, universities and makers of metals. No paper and no figure is copied here. Each one is linked where it is used: in the column `source` of `engine/numbers.csv`, in `engine/DUCTS-VALVES-STRUCTURE-METALS.metals.csv`, and in the briefs. Names of makers and of standards say which class of part is meant.

That we name people and institutions does not mean that they agree with us. None of them has looked at this work.
