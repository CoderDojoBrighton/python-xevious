---
title: More Sounds
weight: 5
---

# Part 4 - {{< param "title" >}}

We've already got sounds for the Zapper, the bombs and the explosions. Let's add three more: a clang when you hit the boss's core, a huge boom when the boss blows up, and a little tune at the start of each new Area. Check that `clang.wav`, `bigboom.wav` and `area.wav` are in Mu's `sounds` folder. You can also download them here: [clang.wav](/python-xevious/sounds/clang.wav), [bigboom.wav](/python-xevious/sounds/bigboom.wav) and [area.wav](/python-xevious/sounds/area.wav).

- In your `hit_boss` function, add `sounds.clang.play()` just under `boss.flash = 10`:

```python
    boss.flash = 10
    sounds.clang.play()
```

- In your `boss_destroyed` function, add `sounds.bigboom.play()` just under the `score += 1000 * area` line:

```python
    score += 1000 * area
    sounds.bigboom.play()
```

- In your `next_area` function, add `sounds.area.play()` as the last line. It plays at the start of each new Area, but not Area 1:

```python
    ground2.image = ground1.image
    sounds.area.play()
```

- Press **Play** and beat a boss!

*Can you make your own sound effects? Free websites like jsfxr let you make retro game sounds. Save them as `.wav` files in the `sounds` folder.*
