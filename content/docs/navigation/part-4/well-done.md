---
title: Well Done!
weight: 6
---

# Part 4 - {{< param "title" >}}

You've written a complete Sky Raider game, with two weapons, flying and ground enemies, lives, a high score, Areas that get harder and a boss at the end of every Area! Take some time to enjoy playing your creation. Remember there are values in the code, like `AREA_LENGTH`, `SCROLL_SPEED`, the dice sizes and the boss's `hits`, that you can tweak to make it more fun.

<img src="/python-xevious/part-4/final_forest.webp" alt="Area 1" style="width:240px;"/>
<img src="/python-xevious/part-4/final_desert.webp" alt="Area 2" style="width:240px;"/>

If you've done all of Part 4, your whole file should look like this:

```python
import random

# Sky Raider

WIDTH = 480
HEIGHT = 640
TITLE = "Sky Raider"
SHIP_SPEED = 4
SCROLL_SPEED = 1
AREA_LENGTH = 1800      # frames in each area: 1800 is 30 seconds

ship = Actor("ship", (WIDTH / 2, HEIGHT - 80))
sight = Actor("sight")
ground1 = Actor("ground1", topleft=(0, 0))
ground2 = Actor("ground1", topleft=(0, -HEIGHT))
zaps = []
flyers = []
tanks = []
bomb = None
boss = None
enemy_shots = []
booms = []

score = 0
high_score = 0
lives = 3
game_over = False
area = 1
distance = 0
banner = 120


def draw():
    ground1.draw()
    ground2.draw()
    for tank in tanks:
        tank.draw()
    if boss:
        boss.draw()
    if bomb:
        bomb.draw()
    sight.draw()
    for zap in zaps:
        zap.draw()
    for flyer in flyers:
        flyer.draw()
    for shot in enemy_shots:
        shot.draw()
    for boom in booms:
        boom.draw()
    if not game_over:
        ship.draw()
    for i in range(lives):
        screen.blit("life", (WIDTH - 26 - i * 20, 12))
    screen.draw.text("SCORE " + str(score), (10, 10), fontsize=32, color="white", owidth=1, ocolor="black")
    screen.draw.text("HIGH " + str(high_score), midtop=(WIDTH / 2, 10), fontsize=32, color="orange", owidth=1, ocolor="black")
    screen.draw.text("AREA " + str(area), (10, 40), fontsize=24, color="white", owidth=1, ocolor="black")
    if banner > 0:
        screen.draw.text("AREA " + str(area), center=(WIDTH / 2, HEIGHT / 3), fontsize=80, color="white", owidth=1, ocolor="black")
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2), fontsize=72, color="yellow", owidth=1, ocolor="black")
        screen.draw.text("Press ENTER to play again", center=(WIDTH / 2, HEIGHT / 2 + 60), fontsize=32, color="white", owidth=1, ocolor="black")


def update():
    global distance, banner
    move_ground()
    move_tanks()
    move_booms()
    if game_over:
        return
    if banner > 0:
        banner -= 1
    distance += 1
    if distance == AREA_LENGTH:
        make_boss()
    move_ship()
    move_zaps()
    move_bomb()
    move_flyers()
    move_boss()
    move_enemy_shots()
    check_zap_hits()
    check_ship_hits()
    make_enemies()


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
    sight.x = ship.x
    sight.y = ship.y - 200
    sight.image = "sight"
    for tank in tanks:
        if tank.alive and sight.colliderect(tank):
            sight.image = "sight_on"
    if boss and sight.distance_to(boss) < 30:
        sight.image = "sight_on"


def move_ground():
    ground1.y += SCROLL_SPEED
    ground2.y += SCROLL_SPEED
    if ground1.top >= HEIGHT:
        ground1.bottom = ground2.top
    if ground2.top >= HEIGHT:
        ground2.bottom = ground1.top


def on_key_down(key):
    global bomb
    if game_over:
        if key == keys.RETURN:
            reset_game()
        return
    if key == keys.SPACE:
        zap = Actor("zap", ship.midtop)
        zaps.append(zap)
        sounds.zap.play()
    if key == keys.B and bomb is None:
        bomb = Actor("bomb", ship.pos)
        bomb.target_y = sight.y
        sounds.drop.play()


def move_zaps():
    for zap in zaps[:]:
        zap.y -= 10
        if zap.bottom < 0:
            zaps.remove(zap)


def make_enemies():
    flyer_chance = max(15, 65 - area * 10)
    tank_chance = max(40, 130 - area * 15)
    if random.randint(1, flyer_chance) == 1:
        flyer = Actor("flyer1", (random.randint(30, WIDTH - 30), -10))
        flyer.dy = 3
        flyer.spin = 0
        if flyer.x < ship.x:
            flyer.dx = 1
        else:
            flyer.dx = -1
        flyers.append(flyer)
    if boss is None and random.randint(1, tank_chance) == 1:
        tank = Actor("tank", (random.randint(30, WIDTH - 30), -20))
        tank.alive = True
        tanks.append(tank)


def move_flyers():
    for flyer in flyers[:]:
        flyer.x += flyer.dx
        flyer.y += flyer.dy
        flyer.spin += 1
        flyer.image = "flyer" + str(flyer.spin // 5 % 4 + 1)
        if flyer.y > HEIGHT / 2:
            flyer.dy = -4
        if random.randint(1, 150) == 1:
            fire_at_ship(flyer)
        if flyer.bottom < -20 or flyer.right < 0 or flyer.left > WIDTH:
            flyers.remove(flyer)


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


def move_tanks():
    for tank in tanks[:]:
        tank.y += SCROLL_SPEED
        if tank.top > HEIGHT:
            tanks.remove(tank)
        elif tank.alive and not game_over and random.randint(1, 300) == 1:
            fire_at_ship(tank)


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
        if boss and boss.distance_to(bomb) < 30:
            hit_boss()
        bomb = None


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


def reset_game():
    global score, lives, game_over, bomb, boss, area, distance, banner
    score = 0
    lives = 3
    game_over = False
    bomb = None
    boss = None
    zaps.clear()
    flyers.clear()
    tanks.clear()
    enemy_shots.clear()
    booms.clear()
    area = 1
    distance = 0
    banner = 120
    ground1.image = "ground1"
    ground2.image = "ground1"
    ship.pos = (WIDTH / 2, HEIGHT - 80)


def next_area():
    global area, distance, banner
    area += 1
    distance = 0
    banner = 120
    ground1.image = "ground" + str((area - 1) % 3 + 1)
    ground2.image = ground1.image
    sounds.area.play()


def make_boss():
    global boss
    boss = Actor("boss", (WIDTH / 2, -100))
    boss.hits = 2 + area
    boss.flash = 0
    boss.dx = 0.5


def move_boss():
    if boss is None:
        return
    if boss.y < 180:
        boss.y += SCROLL_SPEED
    else:
        boss.x += boss.dx
        if boss.left < 10 or boss.right > WIDTH - 10:
            boss.dx = -boss.dx
    if boss.flash > 0:
        boss.flash -= 1
        boss.image = "boss_hit"
    else:
        boss.image = "boss"
    if random.randint(1, 40) == 1:
        fire_at_ship(boss)


def hit_boss():
    boss.hits -= 1
    boss.flash = 10
    sounds.clang.play()
    if boss.hits == 0:
        boss_destroyed()


def boss_destroyed():
    global boss, score, lives
    for i in range(8):
        make_boom((boss.x + random.randint(-80, 80), boss.y + random.randint(-80, 80)))
    score += 1000 * area
    sounds.bigboom.play()
    if lives < 5:
        lives += 1
    boss = None
    next_area()
```

If something isn't working, compare your program with this one, line by line.

# What next?

If you want to add more features to your game the Pygame Zero documentation will help:

https://pygame-zero.readthedocs.io/en/stable/

If you want to add something to the game then talk to a mentor about how you might do it. Here are a few things you might want to try:

- **Hold to fire**: instead of tapping SPACE, check `keyboard.space` in `update`. Add a `zap_timer` that counts down, so you can only fire every 8 frames
- **Bonus lives**: give an extra life every 10,000 points. Hint: remember the score you last got a bonus at
- **A zig-zag enemy**: make a second kind of flyer that flips its `dx` every 30 frames
- **Boss turrets**: make the boss fire from its four red turrets instead of from the middle
- **Your own world**: draw a new ground picture in a paint program. It must be 480 × 640 pixels, and the top edge must match the bottom edge, or you'll see a line where it loops
