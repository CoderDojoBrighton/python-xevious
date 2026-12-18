---
title: Lives and Game Over
weight: 3
---

# Part 3 - {{< param "title" >}}

You'll have 3 lives. Each time a flyer or an enemy shot hits you, you lose one. When they're all gone, it's game over.

- Add these lines just under `score = 0`

```python
lives = 3
game_over = False
```

`game_over` is either `True` or `False`. It's like a light switch.

- Add these functions to the end of your file:

```python
def check_ship_hits():
    for flyer in flyers:
        if ship.distance_to(flyer) < 30:
            ship_hit()
            return
    for shot in enemy_shots:
        if ship.distance_to(shot) < 20:
            ship_hit()
            return


def ship_hit():
    global lives, game_over
    lives -= 1
    make_boom(ship.pos)
    flyers.clear()
    enemy_shots.clear()
    ship.pos = (WIDTH / 2, HEIGHT - 80)
    if lives == 0:
        game_over = True


def reset_game():
    global score, lives, game_over, bomb
    score = 0
    lives = 3
    game_over = False
    bomb = None
    zaps.clear()
    flyers.clear()
    tanks.clear()
    enemy_shots.clear()
    booms.clear()
    ship.pos = (WIDTH / 2, HEIGHT - 80)
```

- When you're hit, we clear away the flyers and enemy shots, so you get a fair restart. `clear()` empties a list.
- Using `distance_to` rather than `colliderect` makes the ship a bit harder to hit, because only the middle of the ship counts.
- `reset_game` puts everything back to how it was at the start, for when you play again.

When the game is over, pressing ENTER should start a new game, and you shouldn't be able to shoot.

- In your `on_key_down` function, add these lines just after `global bomb`:

```python
    if game_over:
        if key == keys.RETURN:
            reset_game()
        return
```

`keys.RETURN` is the Enter key. `return` means "stop here".

Dead tanks can't shoot, and neither should living ones when the game is over.

- In your `move_tanks` function, change the `elif` line to:

```python
        elif tank.alive and not game_over and random.randint(1, 300) == 1:
```

When it's game over, the ground, the tanks and the explosions keep going, but everything else freezes.

- Change your `update` function, so it looks like this:

```python
def update():
    move_ground()
    move_tanks()
    move_booms()
    if game_over:
        return
    move_ship()
    move_zaps()
    move_bomb()
    move_flyers()
    move_enemy_shots()
    check_zap_hits()
    check_ship_hits()
    make_enemies()
```

Finally, we need to show the lives and the game over message. Like the arcade game, we'll show the lives as little ships in the top-right corner.

- In your `draw` function, replace the last four lines (from `for boom in booms:` to the end) with these:

```python
    for boom in booms:
        boom.draw()
    if not game_over:
        ship.draw()
    for i in range(lives):
        screen.blit("life", (WIDTH - 26 - i * 20, 12))
    screen.draw.text("SCORE " + str(score), (10, 10), fontsize=32, color="white", owidth=1, ocolor="black")
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2), fontsize=72, color="yellow", owidth=1, ocolor="black")
        screen.draw.text("Press ENTER to play again", center=(WIDTH / 2, HEIGHT / 2 + 60), fontsize=32, color="white", owidth=1, ocolor="black")
```

`for i in range(lives)` repeats once for each life, with `i` counting 0, 1, 2. `screen.blit` draws the small `life` picture, 20 pixels further left each time.

- Press **Play**. Try to dodge the shots!

<img src="/python-xevious/part-3/game_over.webp" alt="GAME OVER" style="width:240px;"/>

This is a complete game!
