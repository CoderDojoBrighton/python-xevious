---
title: Getting Started
weight: 1
---

# Part 1 - {{< param "title" >}}

## Getting the pictures and sounds

- Download [sky-raider-assets.zip](/python-xevious/sky-raider-assets.zip) and unzip it. Inside are two folders, `images` and `sounds`.
- In Mu, click the **Images** button. This opens Mu's `images` folder. Copy all the pictures into it.
- Click the **Sounds** button and copy all the sounds into Mu's `sounds` folder.

Here are some of the pictures you'll be using:

| Your ship | Flyer | Tank | Crater | Sight | Bomb | Explosion | Boss |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <img src="/python-xevious/images/ship.png" alt="ship"/> | <img src="/python-xevious/images/flyer1.png" alt="flyer"/> | <img src="/python-xevious/images/tank.png" alt="tank"/> | <img src="/python-xevious/images/crater.png" alt="crater"/> | <img src="/python-xevious/images/sight.png" alt="sight"/> | <img src="/python-xevious/images/bomb.png" alt="bomb"/> | <img src="/python-xevious/images/boom2.png" alt="explosion"/> | <img src="/python-xevious/images/boss.png" alt="boss" style="width:64px;"/> |

## A window and a ship

- Press the **New** button in Mu to open a new file and enter the following lines:

```python
# Sky Raider

WIDTH = 480
HEIGHT = 640
TITLE = "Sky Raider"
SHIP_SPEED = 4

ship = Actor("ship", (WIDTH / 2, HEIGHT - 80))


def draw():
    screen.fill((40, 110, 50))
    ship.draw()
```

- Press **Save** and save the file as sky_raider.py
- Press **Play** to see what this code does.

<img src="/python-xevious/part-1/ship.webp" alt="The ship on a green background" style="width:240px;"/>

You should see your ship near the bottom of a tall, green window.

- Pygame Zero looks for `WIDTH` and `HEIGHT` to know how big to make the window. It's tall and thin because the ship flies up the screen, just like in the arcade.
- An **Actor** is anything in the game that has a picture and can move. `"ship"` is the name of the picture, without `.png`. The numbers in brackets are where to put it: `WIDTH / 2` is the middle from left to right, and `HEIGHT - 80` is near the bottom.
- `draw` is a special function. Pygame Zero calls it about 60 times every second. `screen.fill` paints the background green, then we draw the ship on top.
- `SHIP_SPEED` is how fast the ship will fly. We'll use it on the next page.

- Press the **Stop** button to end your program. You have to do this even if you closed the new window.
