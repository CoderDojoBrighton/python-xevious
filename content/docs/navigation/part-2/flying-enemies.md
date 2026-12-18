---
title: Flying Enemies
weight: 2
---

# Part 2 - {{< param "title" >}}

Now for some enemies: spinning ring-shaped flyers that swoop down at you, then turn tail and run, just like in the arcade game.

Enemies should appear at surprising times and places, so we need random numbers.

- Add this line at the very top of your file, above `# Sky Raider`

```python
import random
```

- Add this line just under `zaps = []`

```python
flyers = []
```

- Add these functions to the end of your file:

```python
def make_enemies():
    if random.randint(1, 60) == 1:
        flyer = Actor("flyer1", (random.randint(30, WIDTH - 30), -10))
        flyer.dy = 3
        flyer.spin = 0
        if flyer.x < ship.x:
            flyer.dx = 1
        else:
            flyer.dx = -1
        flyers.append(flyer)


def move_flyers():
    for flyer in flyers[:]:
        flyer.x += flyer.dx
        flyer.y += flyer.dy
        flyer.spin += 1
        flyer.image = "flyer" + str(flyer.spin // 5 % 4 + 1)
        if flyer.y > HEIGHT / 2:
            flyer.dy = -4
        if flyer.bottom < -20 or flyer.right < 0 or flyer.left > WIDTH:
            flyers.remove(flyer)
```

That's a lot, so let's go through it.

- `random.randint(1, 60)` picks a number from 1 to 60, like rolling a 60-sided dice. Only if it rolls a 1 do we make a flyer. Since `update` runs 60 times a second, that's about one new flyer every second.
- Each flyer starts just above the top of the screen. It remembers its own speed: `dx` for sideways and `dy` for down. Flyers drift towards the side your ship is on, which makes them sneakier.
- Once a flyer gets halfway down the screen, its `dy` becomes -4, so it flies back up. When it's gone off the top or the sides, we remove it.

Spinning is done with four pictures, `flyer1` to `flyer4`, like a flip book. `flyer.spin` counts up every frame.

- `flyer.spin // 5` divides by 5 and throws away the remainder, so it goes up by 1 every 5 frames.
- `% 4` gives the remainder after dividing by 4, so it goes 0, 1, 2, 3, 0, 1, 2, 3...
- `+ 1` makes that 1, 2, 3, 4, and `str()` turns it into text, so the picture goes `"flyer1"`, `"flyer2"`, `"flyer3"`, `"flyer4"` and round again.

- Change your `update` function, so it looks like this:

```python
def update():
    move_ground()
    move_ship()
    move_zaps()
    move_flyers()
    make_enemies()
```

- Change your `draw` function, so it draws the flyers after the shots:

```python
def draw():
    ground1.draw()
    ground2.draw()
    for zap in zaps:
        zap.draw()
    for flyer in flyers:
        flyer.draw()
    ship.draw()
```

- Press **Play**

<img src="/python-xevious/part-2/flyers.webp" alt="Spinning flyers" style="width:240px;"/>

Flyers spin down towards you and fly away again. Your shots go straight through them for now.
