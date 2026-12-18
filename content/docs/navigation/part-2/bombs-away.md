---
title: Bombs Away!
weight: 5
---

# Part 2 - {{< param "title" >}}

Pressing B drops a bomb. It flies ahead of your ship and lands where the sight was, turning any tank there into a crater.

- Add this line just under `tanks = []`

```python
bomb = None
```

`None` means "nothing". There's no bomb yet. You can only drop one bomb at a time, so we don't need a list.

- Change your `on_key_down` function, so it looks like this:

```python
def on_key_down(key):
    global bomb
    if key == keys.SPACE:
        zap = Actor("zap", ship.midtop)
        zaps.append(zap)
        sounds.zap.play()
    if key == keys.B and bomb is None:
        bomb = Actor("bomb", ship.pos)
        bomb.target_y = sight.y
        sounds.drop.play()
```

`bomb is None` stops you dropping a second bomb while one is still on its way. The bomb remembers where the sight was when you pressed B. That's where it will land.

- Add this function to the end of your file:

```python
def move_bomb():
    global bomb, score
    if bomb is None:
        return
    bomb.y -= 6
    if bomb.y <= bomb.target_y:
        make_boom(bomb.pos)
        for tank in tanks:
            if tank.alive and tank.distance_to(bomb) < 30:
                tank.alive = False
                tank.image = "crater"
                score += 100
        bomb = None
```

- `return` means "stop here", so nothing happens when there's no bomb.
- The ship is flying forwards, so the bomb flies up the screen until it reaches the target.
- `distance_to` measures how far apart two Actors are. Any tank within 30 pixels is hit: it stops being alive and turns into a crater. The crater keeps scrolling with the ground.
- Afterwards, `bomb = None` means you can drop another one.

- In your `update` function, add `move_bomb()` just under `move_zaps()`:

```python
    move_zaps()
    move_bomb()
```

- In your `draw` function, draw the bomb just after the tanks:

```python
    for tank in tanks:
        tank.draw()
    if bomb:
        bomb.draw()
    sight.draw()
```

- Press **Play**. Line the sight up with a tank and press B.

<img src="/python-xevious/part-2/bomb.webp" alt="Bombing a tank" style="width:240px;"/>

*Can you hit two tanks with one bomb?*
