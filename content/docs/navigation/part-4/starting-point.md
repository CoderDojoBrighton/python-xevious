---
title: Starting Point
weight: 1
---

# Part 4 - {{< param "title" >}}

In this part the game gets **Areas**, like the arcade game. Each Area has its own ground and gets harder, and at the end of each one a huge flying fortress arrives. Bomb its core to beat it and move on to the next Area!

At this point your code should look like this:

```python
import random

# Sky Raider

WIDTH = 480
HEIGHT = 640
TITLE = "Sky Raider"
SHIP_SPEED = 4
SCROLL_SPEED = 1

ship = Actor("ship", (WIDTH / 2, HEIGHT - 80))
sight = Actor("sight")
ground1 = Actor("ground1", topleft=(0, 0))
ground2 = Actor("ground1", topleft=(0, -HEIGHT))
zaps = []
flyers = []
tanks = []
bomb = None
enemy_shots = []
booms = []

score = 0
high_score = 0
lives = 3
game_over = False


def draw():
    ground1.draw()
    ground2.draw()
    for tank in tanks:
        tank.draw()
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
    if game_over:
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2), fontsize=72, color="yellow", owidth=1, ocolor="black")
        screen.draw.text("Press ENTER to play again", center=(WIDTH / 2, HEIGHT / 2 + 60), fontsize=32, color="white", owidth=1, ocolor="black")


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
    if random.randint(1, 60) == 1:
        flyer = Actor("flyer1", (random.randint(30, WIDTH - 30), -10))
        flyer.dy = 3
        flyer.spin = 0
        if flyer.x < ship.x:
            flyer.dx = 1
        else:
            flyer.dx = -1
        flyers.append(flyer)
    if random.randint(1, 120) == 1:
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
