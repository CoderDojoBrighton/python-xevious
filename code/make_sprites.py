"""Draw the Sky Raider pictures: pixel art, doubled in size.

Usage: python make_sprites.py <images folder>
"""
import os, sys, math, random
os.environ["SDL_VIDEODRIVER"] = "dummy"
import pygame

OUT = sys.argv[1] if len(sys.argv) > 1 else "images"
os.makedirs(OUT, exist_ok=True)
pygame.init()
OUTLINE = (30, 30, 45)


def save(s, name, scale=2):
    if scale != 1:
        s = pygame.transform.scale(s, (s.get_width() * scale, s.get_height() * scale))
    pygame.image.save(s, os.path.join(OUT, name + ".png"))


def art(rows, palette):
    w = len(rows[0])
    for r in rows:
        assert len(r) == w, (len(r), w, r)
    s = pygame.Surface((w, len(rows)), pygame.SRCALPHA)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch != ".":
                s.set_at((x, y), palette[ch])
    return s


def surf(w, h):
    return pygame.Surface((w, h), pygame.SRCALPHA)


def outline(s, colour=OUTLINE):
    w, h = s.get_size()
    out = s.copy()
    for y in range(h):
        for x in range(w):
            if s.get_at((x, y)).a == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < w and 0 <= ny < h and s.get_at((nx, ny)).a > 0:
                        out.set_at((x, y), colour)
                        break
    return out


# ---------- the player's fighter ----------
SHIP = [
    ".......kk.......",
    "......kwwk......",
    "......kwwk......",
    ".....kwbbwk.....",
    ".....kwbbwk.....",
    "....kwwbbwwk....",
    "...kwwwggwwwk...",
    "..kwwrwggwrwwk..",
    ".kwwrrwggwrrwwk.",
    "kwwwrwwggwwrwwwk",
    "kwwwwwwggwwwwwwk",
    ".kkwwwwggwwwwkk.",
    "...kwwkggkwwk...",
    "...kk.kook.kk...",
    "......kook......",
    ".......kk.......",
]
SHIP_PAL = {"k": OUTLINE, "w": (225, 230, 240), "g": (150, 155, 175), "b": (80, 160, 255),
            "r": (225, 50, 50), "o": (255, 170, 40)}
ship = art(SHIP, SHIP_PAL)
save(ship, "ship")
save(ship, "life", scale=1)

# ---------- the Zapper shot ----------
z = surf(8, 8)
for x in (1, 5):
    pygame.draw.rect(z, (255, 255, 160), (x, 0, 2, 8))
    pygame.draw.rect(z, (255, 255, 255), (x, 0, 2, 3))
save(z, "zap")

# ---------- spinning ring flyers ----------
for frame, width in enumerate((16, 12, 6, 12), start=1):
    s = surf(16, 16)
    r = pygame.Rect(0, 0, width, 14)
    r.center = (8, 8)
    pygame.draw.ellipse(s, (60, 70, 90), r)
    pygame.draw.ellipse(s, (170, 180, 200), r.inflate(-2, -2))
    if width > 8:
        inner = pygame.Rect(0, 0, width - 8, 6)
        inner.center = (8, 8)
        pygame.draw.ellipse(s, (0, 0, 0, 0), inner)
        pygame.draw.ellipse(s, (230, 60, 60), pygame.Rect(0, 0, 4, 4).move(6, 2 if frame % 2 else 10))
    pygame.draw.line(s, (240, 245, 255), (r.left + 2, 4), (r.left + 2, 11)) if width > 6 else None
    save(outline(s), f"flyer{frame}")

# ---------- tank and crater ----------
TANK = [
    "................",
    "..kkkkkkkkkkkk..",
    "..kddkbbbbkddk..",
    "..kdkbbbbbbkdk..",
    "..kddbbbbbbddk..",
    "..kdkbbkkbbkdk..",
    "..kddbkllkbddk..",
    "..kdkbkllkbkdk..",
    "..kddbbkkbbddk..",
    "..kdkbbbbbbkdk..",
    "..kddbbllbbddk..",
    "..kdkkbllbkkdk..",
    "..kkkkkllkkkkk..",
    ".......ll.......",
    ".......kk.......",
    "................",
]
save(art(TANK, {"k": OUTLINE, "d": (70, 70, 80), "b": (110, 125, 160), "l": (60, 70, 90)}), "tank")
c = surf(16, 16)
rnd = random.Random(2)
pygame.draw.ellipse(c, (55, 40, 30), (1, 2, 14, 12))
pygame.draw.ellipse(c, (30, 22, 18), (4, 5, 8, 6))
for _ in range(8):
    c.set_at((rnd.randint(1, 14), rnd.randint(2, 13)), (90, 70, 50))
save(c, "crater")

# ---------- bomb sight, bomb, enemy shot ----------
for name, colour in (("sight", (255, 255, 255)), ("sight_on", (255, 50, 50))):
    s = surf(16, 16)
    for (x0, y0, x1, y1) in ((0, 0, 4, 0), (0, 0, 0, 4), (15, 0, 11, 0), (15, 0, 15, 4),
                             (0, 15, 4, 15), (0, 15, 0, 11), (15, 15, 11, 15), (15, 15, 15, 11)):
        pygame.draw.line(s, colour, (x0, y0), (x1, y1))
    pygame.draw.line(s, colour, (7, 6), (7, 9))
    pygame.draw.line(s, colour, (6, 7), (9, 7))
    save(outline(s), name)
b = surf(6, 6)
pygame.draw.circle(b, (40, 40, 50), (3, 3), 3)
b.set_at((2, 1), (200, 200, 220))
save(outline(b), "bomb")
e = surf(4, 4)
e.fill((255, 120, 60))
e.fill((255, 255, 200), (1, 1, 2, 2))
save(e, "enemy_shot")

# ---------- explosions ----------
for frame in (1, 2, 3):
    s = surf(16, 16)
    rnd = random.Random(frame)
    if frame == 1:
        pygame.draw.circle(s, (255, 200, 60), (8, 8), 5)
        pygame.draw.circle(s, (255, 255, 230), (8, 8), 3)
    elif frame == 2:
        pygame.draw.circle(s, (230, 80, 30), (8, 8), 7)
        pygame.draw.circle(s, (255, 190, 60), (8, 8), 5)
        pygame.draw.circle(s, (255, 250, 200), (8, 8), 2)
    else:
        for _ in range(9):
            x, y = rnd.randint(3, 12), rnd.randint(3, 12)
            pygame.draw.circle(s, rnd.choice([(120, 110, 110), (90, 85, 90), (200, 90, 40)]), (x, y), rnd.randint(2, 3))
    save(s, f"boom{frame}")

# ---------- the boss: a flying fortress with a glowing core ----------
def boss(hit):
    s = surf(96, 96)
    hull = (205, 205, 220) if hit else (120, 125, 140)
    dark = (235, 235, 245) if hit else (80, 85, 100)
    light = (255, 255, 255) if hit else (165, 170, 185)
    octagon = [(28, 2), (68, 2), (94, 28), (94, 68), (68, 94), (28, 94), (2, 68), (2, 28)]
    pygame.draw.polygon(s, OUTLINE, octagon)
    inner = [(29, 5), (67, 5), (91, 29), (91, 67), (67, 91), (29, 91), (5, 67), (5, 29)]
    pygame.draw.polygon(s, hull, inner)
    for i in range(8):
        a = math.radians(i * 45 + 22.5)
        pygame.draw.line(s, dark, (48, 48), (48 + 46 * math.cos(a), 48 + 46 * math.sin(a)), 2)
    pygame.draw.circle(s, dark, (48, 48), 30)
    pygame.draw.circle(s, light, (48, 48), 28, 2)
    for (x, y) in ((22, 22), (74, 22), (22, 74), (74, 74)):
        pygame.draw.circle(s, OUTLINE, (x, y), 7)
        pygame.draw.circle(s, (200, 60, 60) if not hit else (255, 200, 200), (x, y), 5)
        pygame.draw.circle(s, (255, 180, 180), (x - 1, y - 1), 2)
    for (x, y, w, h) in ((40, 6, 16, 6), (40, 84, 16, 6), (6, 40, 6, 16), (84, 40, 6, 16)):
        pygame.draw.rect(s, dark, (x, y, w, h))
    pygame.draw.circle(s, OUTLINE, (48, 48), 12)
    pygame.draw.circle(s, (255, 255, 255) if hit else (230, 40, 40), (48, 48), 10)
    pygame.draw.circle(s, (255, 255, 255) if hit else (255, 200, 60), (48, 48), 6)
    pygame.draw.circle(s, (255, 255, 255), (46, 46), 2)
    return s


save(boss(False), "boss")
save(boss(True), "boss_hit")


# ---------- three scrolling grounds, 480 x 640, top and bottom join up ----------
def ground(kind):
    W, H = 240, 320
    s = pygame.Surface((W, H))
    rnd = random.Random({"forest": 1, "desert": 2, "snow": 3}[kind])
    base, dots, dots2 = {
        "forest": ((40, 110, 50), (30, 85, 40), (60, 135, 60)),
        "desert": ((205, 175, 110), (185, 150, 90), (225, 200, 140)),
        "snow": ((215, 225, 235), (190, 205, 220), (245, 248, 252)),
    }[kind]
    s.fill(base)

    def wrap_blob(x, y, r, colour):
        for dy in (-H, 0, H):
            pygame.draw.circle(s, colour, (x, y + dy), r)

    for _ in range(260):
        wrap_blob(rnd.randint(0, W), rnd.randint(0, H), rnd.randint(2, 6), rnd.choice([dots, dots2]))
    # a winding river (or dry riverbed / frozen stream)
    water = {"forest": (50, 110, 190), "desert": (160, 125, 75), "snow": (150, 195, 230)}[kind]
    edge = {"forest": (110, 160, 210), "desert": (140, 105, 60), "snow": (120, 165, 205)}[kind]
    for y in range(H):
        cx = W * 0.65 + 35 * math.sin(2 * math.pi * y / H) + 12 * math.sin(4 * math.pi * y / H + 1)
        s.fill(edge, (int(cx) - 14, y, 28, 1))
        s.fill(water, (int(cx) - 11, y, 22, 1))
    # a straight road with dashes, like the lines in the original
    road = {"forest": (150, 130, 90), "desert": (235, 215, 160), "snow": (160, 170, 185)}[kind]
    s.fill(road, (40, 0, 10, H))
    for y in range(0, H, 20):
        s.fill(tuple(min(255, c + 40) for c in road), (44, y, 2, 10))
    # a few rocks or trees across the road edges
    for _ in range(18):
        x, y = rnd.randint(0, W), rnd.randint(0, H)
        colour = {"forest": (20, 60, 25), "desert": (150, 120, 80), "snow": (120, 130, 145)}[kind]
        wrap_blob(x, y, 3, colour)
    return s


for i, kind in enumerate(("forest", "desert", "snow"), start=1):
    save(ground(kind), f"ground{i}")
print("ok")
