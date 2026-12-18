---
title: High Score
weight: 4
---

# Part 3 - {{< param "title" >}}

Let's remember the best score, so there's something to beat in your next game.

- Add this line just under `score = 0` (the one at the top of your file, not the one inside `reset_game`):

```python
high_score = 0
```

- Change your `ship_hit` function. Add `high_score` to the `global` line, and add two lines inside the `if lives == 0:` part, so it looks like this:

```python
def ship_hit():
    global lives, game_over, high_score
    lives -= 1
    make_boom(ship.pos)
    flyers.clear()
    enemy_shots.clear()
    ship.pos = (WIDTH / 2, HEIGHT - 80)
    if lives == 0:
        game_over = True
        if score > high_score:
            high_score = score
```

- In your `draw` function, show it in the middle of the top of the screen. Add this line just under the `SCORE` line:

```python
    screen.draw.text("HIGH " + str(high_score), midtop=(WIDTH / 2, 10), fontsize=32, color="orange", owidth=1, ocolor="black")
```

`reset_game` doesn't touch `high_score`, so it stays when you play again.

- Press **Play** and see if you can beat your high score.

<img src="/python-xevious/part-3/high_score.webp" alt="The high score" style="width:240px;"/>
