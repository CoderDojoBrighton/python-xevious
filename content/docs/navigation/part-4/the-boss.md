---
title: The Boss
weight: 3
---

# Part 4 - {{< param "title" >}}

In the arcade game, a huge flying fortress appears near the end of each Area. Instead of going straight to the next Area, we'll make a boss arrive. It comes down the screen, then hovers, sliding from side to side and firing at you. Like the fortress in Xevious, it's so low that it's a ground target: your Zapper shots fly over it, and you'll need bombs to beat it.

- Near the top of your file, add this line just under `bomb = None` (the one with no spaces in front of it)

```python
boss = None
```

- Add these functions to the end of your file:

```python
def make_boss():
    global boss
    boss = Actor("boss", (WIDTH / 2, -100))
    boss.hits = 2 + area
    boss.flash = 0
    boss.dx = 0.5


def move_boss():
    if boss is None:
        return
    if boss.y < 180:
        boss.y += SCROLL_SPEED
    else:
        boss.x += boss.dx
        if boss.left < 10 or boss.right > WIDTH - 10:
            boss.dx = -boss.dx
    if boss.flash > 0:
        boss.flash -= 1
        boss.image = "boss_hit"
    else:
        boss.image = "boss"
    if random.randint(1, 40) == 1:
        fire_at_ship(boss)
```

- The boss starts above the top of the screen. `boss.hits` is how many bombs it takes to beat it: 3 in Area 1, 4 in Area 2, and so on.
- It moves down with the ground until it's 180 pixels down the screen. Then it slides sideways, and turns round when it gets near an edge. `boss.dx = -boss.dx` flips its direction.
- `boss.flash` will make the boss flash white for a moment when it's hit. We'll use it on the next page.
- About once every 40 frames, the boss fires at you.

- In your `update` function, change the two lines that start the next Area, so they make the boss instead:

```python
    if distance == AREA_LENGTH:
        make_boss()
```

- Add `move_boss()` just under `move_flyers()`:

```python
    move_flyers()
    move_boss()
```

While the boss is here, no more tanks should come.

- In your `make_enemies` function, change the tank `if` line to:

```python
    if boss is None and random.randint(1, tank_chance) == 1:
```

The boss is low down, so it's drawn with the things on the ground.

- In your `draw` function, draw the boss just after the tanks:

```python
    for tank in tanks:
        tank.draw()
    if boss:
        boss.draw()
```

A new game shouldn't have a boss.

- In your `reset_game` function, add `boss` to the `global` line, and add `boss = None` just under `bomb = None`:

```python
    global score, lives, game_over, bomb, boss, area, distance, banner
```

```python
    bomb = None
    boss = None
```

- Press **Play** and wait for the boss. (Change `AREA_LENGTH` to 300 to meet it sooner.)

<img src="/python-xevious/part-4/boss.webp" alt="The boss" style="width:240px;"/>

You can't beat it yet. That's next!
