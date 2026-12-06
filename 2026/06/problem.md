

Day 6 - Advent of Code 2026





[Advent of Code](/)
===================

* [[About]](/2026/about)
* [[Events]](/2026/events)
* [[Shop]](/2026/shop)
* [[Settings]](/2026/settings)
* [[Log Out]](/2026/auth/logout)
Alex Rod 10\*

int y=[2026](/2026);
====================

* [[Calendar]](/2026)
* [[AoC++]](/2026/support)
* [[Sponsors]](/2026/sponsors)
* [[Leaderboards]](/2026/leaderboard/private)
* [[Stats]](/2026/stats)

Our [sponsors](/2026/sponsors) help make Advent of Code possible:[Jane Street](/2026/sponsors/redirect?url=https%3A%2F%2Fwww%2Ejanestreet%2Ecom%2F) - We're a global trading firm with offices in New York, London, Hong Kong, Singapore, and Amsterdam. We use machine learning, statistics, distributed systems, and programmable hardware to trade on markets around the world.

--- Day 6: Obscured Airfield ---
--------------------------------

Visibility from the storms is so bad that you don't even notice the towering [control tower](https://en.wikipedia.org/wiki/Air_traffic_control#Airport_traffic_control_tower) until you're almost right next to it. Although there haven't been any planes in or out recently, an entire delivery of *pixie dust* is still here from one of the last planes that made it in. Since it's not a very safe substance to handle, the Elves shoo you away while they transfer it to the train.

Because no planes are flying, the airfield staff are taking this opportunity to install a completely new airfield lighting system. The lighting system is a *large, square grid of lights*; each light is connected to the orthogonally (not diagonally) adjacent lights by *wires*.

There's just one problem: the lighting system is currently *all tangled up*, and the Elves are having trouble untangling it. Fortunately, it comes with an *instruction manual* (your puzzle input) which describes *which lights are connected* to which other lights.

For example, suppose you had the following instruction manual:

```
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3

```

Each line of text contains the ID of a light, a dash, and then a comma-separated list of other light IDs that the first light is connected to. So, the line `7-8` means "light `7` is connected to light `8`", while the line `5-7,6,2` means "light `5` is connected to light `7`, light `6`, and light `2`" (but says nothing about whether lights `7`, `6`, or `2` are connected with each other). Connections aren't directional; `1-2` means the same thing as `2-1`.

Visually, the above example unfolds into the following shape:

```
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7

```

To begin, the Elves would like to know the ID of the light which is *exactly in the middle of the grid*. In the above example, the ID of the light in the middle of the grid is `6`.

Analyze the wire connections described in the instruction manual. *What is the ID of the light which is exactly in the middle of the grid?*

To begin, [get your puzzle input](6/input).

Answer:  

You can also [Shareon
[Bluesky](https://bsky.app/intent/compose?text=%22Obscured+Airfield%22+%2D+Day+6+%2D+Advent+of+Code+2026+%23AdventOfCode+https%3A%2F%2Fadventofcode%2Ecom%2F2026%2Fday%2F6)
[Twitter](https://twitter.com/intent/tweet?text=%22Obscured+Airfield%22+%2D+Day+6+%2D+Advent+of+Code+2026&url=https%3A%2F%2Fadventofcode%2Ecom%2F2026%2Fday%2F6&related=ericwastl&hashtags=AdventOfCode)
[Mastodon](javascript:void(0);)] this puzzle.






