---
title: The Blaster
weight: 4
---

# Part 2 - {{< param "title" >}}

This is the part that makes it Xevious! Tanks will roll by on the ground, and a bomb sight will float in front of your ship. When a tank is inside the sight, it turns red. On the next page you'll drop bombs on them.

- Add this line just under the `ship = Actor(...)` line:

```python
sight = Actor("sight")
```

- Add this line just under `flyers = []`

```python
tanks = []
```

The sight always stays 200 pixels in front of the ship.

- Add these lines to the end of your `move_ship` function:

```python
    sight.x = ship.x
    sight.y = ship.y - 200
    sight.image = "sight"
    for tank in tanks:
        if tank.alive and sight.colliderect(tank):
            sight.image = "sight_on"
```

Each time, we start with the white sight picture. If a living tank is inside the sight, we swap it for the red picture. Red means "bomb now!"

- Add these lines to the end of your `make_enemies` function, lined up with the first `if`:

```python
    if random.randint(1, 120) == 1:
        tank = Actor("tank", (random.randint(30, WIDTH - 30), -20))
        tank.alive = True
        tanks.append(tank)
```

That's about one tank every two seconds. `tank.alive` remembers whether it's been bombed yet.

Tanks are on the ground, so they move at exactly the same speed as the ground.

- Add this function to the end of your file:

```python
def move_tanks():
    for tank in tanks[:]:
        tank.y += SCROLL_SPEED
        if tank.top > HEIGHT:
            tanks.remove(tank)
```

- Change your `update` function, so it moves the tanks:

```python
def update():
    move_ground()
    move_tanks()
    move_booms()
    move_ship()
    move_zaps()
    move_flyers()
    check_zap_hits()
    make_enemies()
```

Things on the ground go at the back.

- In your `draw` function, add these lines straight after the two ground lines:

```python
    for tank in tanks:
        tank.draw()
    sight.draw()
```

- Press **Play**. Fly so that a tank is inside the sight.

<img src="/python-xevious/part-2/sight.webp" alt="The sight turns red over a tank" style="width:240px;"/>
