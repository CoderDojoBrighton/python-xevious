---
title: Areas
weight: 2
---

# Part 4 - {{< param "title" >}}

In Xevious, the levels are called **Areas**. Each of ours will last 30 seconds. Then the next Area starts (on the next page we'll make a boss arrive first), with a different ground: forest, then desert, then snow, then back to the forest. Each Area has more enemies than the last.

- Add this line just under `SCROLL_SPEED = 1`

```python
AREA_LENGTH = 1800      # frames in each area: 1800 is 30 seconds
```

- Add these lines just under `game_over = False` (the one at the top of your file, not the one inside `reset_game`):

```python
area = 1
distance = 0
banner = 120
```

- `area` is the Area we're in.
- `distance` counts how many frames we've flown in this Area.
- `banner` counts down the frames that the big "AREA" message shows for. 120 frames is 2 seconds.

- Add this function to the end of your file:

```python
def next_area():
    global area, distance, banner
    area += 1
    distance = 0
    banner = 120
    ground1.image = "ground" + str((area - 1) % 3 + 1)
    ground2.image = ground1.image
```

There are three ground pictures: `ground1` (forest), `ground2` (desert) and `ground3` (snow). These are picture names, not the `ground1` and `ground2` Actors, which both start with the forest picture. `(area - 1) % 3 + 1` goes 1, 2, 3, 1, 2, 3... as the Area goes 1, 2, 3, 4, 5, 6..., so the grounds go round and round. Both pieces of ground change to the new picture.

- Change your `update` function, so it counts the distance and starts the next Area:

```python
def update():
    global distance, banner
    move_ground()
    move_tanks()
    move_booms()
    if game_over:
        return
    if banner > 0:
        banner -= 1
    distance += 1
    if distance == AREA_LENGTH:
        next_area()
    move_ship()
    move_zaps()
    move_bomb()
    move_flyers()
    move_enemy_shots()
    check_zap_hits()
    check_ship_hits()
    make_enemies()
```

Each Area should be harder. We'll make the dice for flyers and tanks smaller as the Area goes up, so they come more often.

- Change the start of your `make_enemies` function, so it looks like this:

```python
def make_enemies():
    flyer_chance = max(15, 65 - area * 10)
    tank_chance = max(40, 130 - area * 15)
    if random.randint(1, flyer_chance) == 1:
```

- In Area 1 the flyer dice has `65 - 10`, which is 55 sides. In Area 2 it has 45, and so on. `max(15, ...)` stops it ever going below 15, or the screen would fill up with flyers!
- Further down the function, change `random.randint(1, 120)` to `random.randint(1, tank_chance)`:

```python
    if random.randint(1, tank_chance) == 1:
```

A new game should start back in Area 1, in the forest.

- Change your `reset_game` function. Add `area, distance, banner` to the `global` line, and add these lines just above the last line, `ship.pos = ...`:

```python
    area = 1
    distance = 0
    banner = 120
    ground1.image = "ground1"
    ground2.image = "ground1"
```

The `global` line should now be:

```python
    global score, lives, game_over, bomb, area, distance, banner
```

Finally, show which Area you're in, and the big banner at the start of each Area.

- In your `draw` function, add these lines just under the `HIGH` line:

```python
    screen.draw.text("AREA " + str(area), (10, 40), fontsize=24, color="white", owidth=1, ocolor="black")
    if banner > 0:
        screen.draw.text("AREA " + str(area), center=(WIDTH / 2, HEIGHT / 3), fontsize=80, color="white", owidth=1, ocolor="black")
```

- Press **Play** and fly through the Areas.

<img src="/python-xevious/part-4/area1.webp" alt="AREA 1" style="width:240px;"/>
<img src="/python-xevious/part-4/area2.webp" alt="AREA 2, the desert" style="width:240px;"/>

*To try the Areas quickly, change `AREA_LENGTH` to 300. Change it back afterwards.*
