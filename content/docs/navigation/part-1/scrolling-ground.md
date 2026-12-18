---
title: Scrolling Ground
weight: 3
---

# Part 1 - {{< param "title" >}}

Now let's make the forest and river slide down the screen forever, so it feels like you're flying forwards.

Here's the trick: we use two copies of the ground picture, one on the screen and one stacked just above it, out of sight. Both slide down. When one falls off the bottom, we lift it back up to the top. The picture is drawn so its top and bottom join up perfectly, so you never see the join.

- Add this line just under `SHIP_SPEED = 4`

```python
SCROLL_SPEED = 1
```

- Add these lines just under the `ship = Actor(...)` line:

```python
ground1 = Actor("ground1", topleft=(0, 0))
ground2 = Actor("ground1", topleft=(0, -HEIGHT))
```

`ground1` is the name of the forest picture. `topleft=(0, 0)` puts the top-left corner of the picture in the top-left corner of the window. `ground2` starts at `-HEIGHT`, which means one whole screen above the window.

- Change your `draw` function, so it draws the ground instead of filling the screen green. Things drawn first end up at the back, so the ground must come before the ship.

```python
def draw():
    ground1.draw()
    ground2.draw()
    ship.draw()
```

- Change your `update` function, so it moves the ground too:

```python
def update():
    move_ground()
    move_ship()
```

- Add this function to the end of your file:

```python
def move_ground():
    ground1.y += SCROLL_SPEED
    ground2.y += SCROLL_SPEED
    if ground1.top >= HEIGHT:
        ground1.bottom = ground2.top
    if ground2.top >= HEIGHT:
        ground2.bottom = ground1.top
```

The `if` lines say: "if this piece has slid right off the bottom, put it back on top of the other piece".

- Press **Play**

<img src="/python-xevious/part-1/ground.webp" alt="The scrolling forest and river" style="width:240px;"/>

*Can you set `SCROLL_SPEED` to 5 for a super-fast jet, or 0 to stop the world?*

- Put it back to 1 before you carry on.
