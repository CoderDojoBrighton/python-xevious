---
title: Beating the Boss
weight: 4
---

# Part 4 - {{< param "title" >}}

The boss's weak spot is the glowing core in its middle. Bomb the core enough times and the whole fortress blows up. You get 1000 points times the Area number (1000 in Area 1, 2000 in Area 2, and so on), an extra life, and you move on to the next Area.

- Add these functions to the end of your file:

```python
def hit_boss():
    boss.hits -= 1
    boss.flash = 10
    if boss.hits == 0:
        boss_destroyed()


def boss_destroyed():
    global boss, score, lives
    for i in range(8):
        make_boom((boss.x + random.randint(-80, 80), boss.y + random.randint(-80, 80)))
    score += 1000 * area
    if lives < 5:
        lives += 1
    boss = None
    next_area()
```

- Each hit takes one off `boss.hits`, and makes it flash for 10 frames. When `hits` gets to 0, it's destroyed.
- `for i in range(8)` makes 8 explosions in random places all over the boss, for a really big bang.
- You get an extra life, but never more than 5, or the little ships would run into the high score.

Now the bomb needs to check whether it landed on the core.

- In your `move_bomb` function, add two lines just above `bomb = None`, so the end of the function looks like this:

```python
        for tank in tanks:
            if tank.alive and tank.distance_to(bomb) < 30:
                tank.alive = False
                tank.image = "crater"
                score += 100
        if boss and boss.distance_to(bomb) < 30:
            hit_boss()
        bomb = None
```

`boss.distance_to(bomb)` measures from the middle of the boss, which is where the core is. `if boss and ...` checks there **is** a boss first. If `boss` is `None`, Python doesn't even look at the rest of the line.

The sight should turn red over the core, too.

- Add these lines to the end of your `move_ship` function:

```python
    if boss and sight.distance_to(boss) < 30:
        sight.image = "sight_on"
```

- Press **Play** and beat the boss! The bomb takes about half a second to land and the boss keeps sliding, so you'll need to aim a little ahead of it.

<img src="/python-xevious/part-4/destroyed.webp" alt="The boss blows up" style="width:240px;"/>

*Can you make the boss even tougher? Try changing `2 + area` to `area * 3`.*
