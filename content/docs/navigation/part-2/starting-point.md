---
title: Starting Point
weight: 1
---

# Part 2 - {{< param "title" >}}

At this point your code should look like this:

```python
# Sky Raider

WIDTH = 480
HEIGHT = 640
TITLE = "Sky Raider"
SHIP_SPEED = 4
SCROLL_SPEED = 1

ship = Actor("ship", (WIDTH / 2, HEIGHT - 80))
ground1 = Actor("ground1", topleft=(0, 0))
ground2 = Actor("ground1", topleft=(0, -HEIGHT))
zaps = []


def draw():
    ground1.draw()
    ground2.draw()
    for zap in zaps:
        zap.draw()
    ship.draw()


def update():
    move_ground()
    move_ship()
    move_zaps()


def move_ship():
    if keyboard.left:
        ship.x -= SHIP_SPEED
    if keyboard.right:
        ship.x += SHIP_SPEED
    if keyboard.up:
        ship.y -= SHIP_SPEED
    if keyboard.down:
        ship.y += SHIP_SPEED
    if ship.left < 0:
        ship.left = 0
    if ship.right > WIDTH:
        ship.right = WIDTH
    if ship.top < HEIGHT / 2:
        ship.top = HEIGHT / 2
    if ship.bottom > HEIGHT:
        ship.bottom = HEIGHT


def move_ground():
    ground1.y += SCROLL_SPEED
    ground2.y += SCROLL_SPEED
    if ground1.top >= HEIGHT:
        ground1.bottom = ground2.top
    if ground2.top >= HEIGHT:
        ground2.bottom = ground1.top


def on_key_down(key):
    if key == keys.SPACE:
        zap = Actor("zap", ship.midtop)
        zaps.append(zap)
        sounds.zap.play()


def move_zaps():
    for zap in zaps[:]:
        zap.y -= 10
        if zap.bottom < 0:
            zaps.remove(zap)
```
