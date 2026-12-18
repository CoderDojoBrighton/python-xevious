---
title: The Zapper
weight: 4
---

# Part 1 - {{< param "title" >}}

Pressing SPACE will fire shots up the screen with a zap sound.

You might have lots of shots on the screen at once, so we keep them in a **list**. A list is like a box we can put things into and take things out of.

- Add this line just under the `ground2` line:

```python
zaps = []
```

The `[]` means "an empty list". There are no shots yet.

Pygame Zero calls `on_key_down` once every time a key is pressed. We need a function to move the shots, too.

- Add these functions to the end of your file:

```python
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

- `ship.midtop` is the middle of the top edge of the ship: its nose. That's where a new shot appears. `zaps.append(zap)` puts it into the list.
- `sounds.zap.play()` plays the sound `sounds/zap.wav`.
- `for zap in zaps` means "do this for every shot in the list, one at a time". Each shot moves up 10, and once it's gone off the top we take it out of the list so the computer can forget about it.

Why `zaps[:]` and not `zaps`? The `[:]` makes a copy of the list. We look through the copy while taking things out of the real list. If you take things out of a list while you're still going through it, Python can skip some by mistake.

- Change your `update` function, so it moves the shots:

```python
def update():
    move_ground()
    move_ship()
    move_zaps()
```

- Change your `draw` function, so it draws the shots after the ground but before the ship:

```python
def draw():
    ground1.draw()
    ground2.draw()
    for zap in zaps:
        zap.draw()
    ship.draw()
```

- Press **Play** and press SPACE.

<img src="/python-xevious/part-1/zap.webp" alt="Zapper shots" style="width:240px;"/>

Shots whizz off the top of the screen.
