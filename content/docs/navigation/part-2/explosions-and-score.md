---
title: Explosions and Score
weight: 3
---

# Part 2 - {{< param "title" >}}

Let's make the flyers explode when they're zapped, and score 50 points for each one.

- Add these lines just under `flyers = []`

```python
booms = []

score = 0
```

An explosion is an Actor that disappears after a short time. Each one has a `timer` that counts down, and three pictures that make it grow into a fireball and then turn to smoke.

- Add these functions to the end of your file:

```python
def make_boom(position):
    boom = Actor("boom1", position)
    boom.timer = 15
    booms.append(boom)
    sounds.boom.play()


def move_booms():
    for boom in booms[:]:
        boom.timer -= 1
        boom.image = "boom" + str(3 - boom.timer // 5)
        if boom.timer == 0:
            booms.remove(boom)


def check_zap_hits():
    global score
    for flyer in flyers[:]:
        for zap in zaps[:]:
            if flyer.colliderect(zap):
                flyers.remove(flyer)
                zaps.remove(zap)
                make_boom(flyer.pos)
                score += 50
                break
```

- 15 frames is a quarter of a second. While the timer counts down from 14 to 10, `3 - boom.timer // 5` is 1. From 9 to 5 it's 2, and from 4 down it's 3. So the explosion shows `boom1`, then `boom2`, then `boom3`.
- `colliderect` is `True` when two pictures overlap.
- `global score` tells Python we want to change the `score` at the top of the program, not make a new one.
- `break` stops checking this flyer, because it's already been blown up.

- Change your `update` function, so it calls the new functions:

```python
def update():
    move_ground()
    move_booms()
    move_ship()
    move_zaps()
    move_flyers()
    check_zap_hits()
    make_enemies()
```

- Change your `draw` function, so it shows the explosions and the score:

```python
def draw():
    ground1.draw()
    ground2.draw()
    for zap in zaps:
        zap.draw()
    for flyer in flyers:
        flyer.draw()
    for boom in booms:
        boom.draw()
    ship.draw()
    screen.draw.text("SCORE " + str(score), (10, 10), fontsize=32, color="white", owidth=1, ocolor="black")
```

`str(score)` turns the number into text, so it can be stuck onto the word "SCORE". `owidth` and `ocolor` draw a black outline round the letters, so you can read them over the forest, the desert and even the snow.

Watch out: Pygame Zero uses the American spelling `color`, not `colour`. If you spell it the British way here, you'll get an error!

- Press **Play** and zap some flyers.

<img src="/python-xevious/part-2/score.webp" alt="Zapping flyers" style="width:240px;"/>

*Can you make each flyer worth 100 points?*
