---
title: Fly!
weight: 2
---

# Part 1 - {{< param "title" >}}

Pygame Zero also calls `update` 60 times a second. That's where we move things.

- Add these functions to the end of your file:

```python
def update():
    move_ship()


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
```

- `keyboard.left` is `True` while the Left arrow key is held down.
- `x` is how far across the screen, and `y` is how far **down**. So moving up means making `y` smaller, which is why up uses `-=`. `ship.x -= SHIP_SPEED` is a short way of writing `ship.x = ship.x - SHIP_SPEED`.
- Every Actor knows where its `left`, `right`, `top` and `bottom` edges are. If an edge goes past the side of the window, we push it back. The ship also can't go higher than halfway up, because we need room to see the enemies coming.

- Press **Play** and fly around with the arrow keys.

*Can you change `SHIP_SPEED` to 10, then 1? Which feels best?*

- Put it back to 4 when you've finished.
