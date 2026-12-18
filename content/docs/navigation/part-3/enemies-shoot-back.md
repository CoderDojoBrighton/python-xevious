---
title: Enemies Shoot Back
weight: 2
---

# Part 3 - {{< param "title" >}}

Right now nothing can hurt you. Let's make the flyers and tanks fire at you.

- Near the top of your file, add this line just under `bomb = None` (the one with no spaces in front of it, not the one inside `move_bomb`)

```python
enemy_shots = []
```

How does an enemy aim? It works out how far away the ship is across and down, then splits that journey into 80 small steps.

- Add these functions to the end of your file:

```python
def fire_at_ship(enemy):
    shot = Actor("enemy_shot", enemy.pos)
    shot.dx = (ship.x - enemy.x) / 80
    shot.dy = (ship.y - enemy.y) / 80
    enemy_shots.append(shot)


def move_enemy_shots():
    for shot in enemy_shots[:]:
        shot.x += shot.dx
        shot.y += shot.dy
        if shot.x < 0 or shot.x > WIDTH or shot.y < 0 or shot.y > HEIGHT:
            enemy_shots.remove(shot)
```

After 80 steps the shot reaches where the ship **was** when it fired, so keep moving!

Now let's make the enemies open fire.

- In your `move_flyers` function, add two lines just after the `flyer.dy = -4` line, lined up with the `if` above:

```python
        if flyer.y > HEIGHT / 2:
            flyer.dy = -4
        if random.randint(1, 150) == 1:
            fire_at_ship(flyer)
```

- Change your `move_tanks` function, so only living tanks shoot:

```python
def move_tanks():
    for tank in tanks[:]:
        tank.y += SCROLL_SPEED
        if tank.top > HEIGHT:
            tanks.remove(tank)
        elif tank.alive and random.randint(1, 300) == 1:
            fire_at_ship(tank)
```

`elif` means "else if". A crater isn't alive, so it can't shoot.

- In your `update` function, add `move_enemy_shots()` just under `move_flyers()`:

```python
    move_flyers()
    move_enemy_shots()
```

- In your `draw` function, draw the enemy shots just after the flyers:

```python
    for flyer in flyers:
        flyer.draw()
    for shot in enemy_shots:
        shot.draw()
```

- Press **Play**

<img src="/python-xevious/part-3/shots.webp" alt="Enemy shots" style="width:240px;"/>

Orange shots come at you. They can't hurt you yet. That comes next!
