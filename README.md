# Python Sky Raider

A step-by-step tutorial for building Sky Raider, a scrolling shooter that plays like the 1983 arcade game Xevious, in Python using [Pygame Zero](https://pygame-zero.readthedocs.io/) and the [Mu editor](https://codewith.mu/).

Fly over forests, deserts and snowfields. Zap the spinning flyers in the air, bomb the tanks on the ground, and at the end of every Area, bomb the core of a huge flying fortress to move on.

The tutorial is published at https://coderdojobrighton.github.io/python-xevious

## What's in this repository

```text
python-xevious/
├── code/sky_raider.py    # The finished game (with all the Part 4 extras)
├── code/make_sprites.py  # Draws the pixel-art pictures and the three grounds
├── content/              # The tutorial pages (Markdown, built with Hugo)
├── static/               # Screenshots, the game's pictures and sounds, and the favicon
├── themes/hugo-book/     # The Hugo theme
└── hugo.toml             # Hugo settings
```

The pictures are in `static/images`, and bundled with the sounds in `static/sky-raider-assets.zip`. To redraw them, run `python code/make_sprites.py static/images` (needs Pygame). The three ground pictures are 480 × 640 and join up top to bottom, so they scroll forever.

## The tutorial

1. **Part 1** - your ship, the scrolling ground and the Zapper
2. **Part 2** - spinning flyers, explosions, a score, tanks and the Blaster
3. **Part 3** - enemies that shoot back, lives, game over and a high score
4. **Part 4** - Areas that get harder, an end-of-Area boss, and more sounds

## Run the finished game

Open `code/sky_raider.py` in Mu, switch to **Pygame Zero** mode and press **Play**. The game needs its pictures and sounds, so first copy the files from `static/images` into Mu's images folder and `static/sounds` into Mu's sounds folder (the **Images** and **Sounds** buttons in Mu open them).

Without Mu, install Pygame Zero and run it with `pgzrun`:

```bash
pip install pgzero
cp -r static/images static/sounds code/
pgzrun code/sky_raider.py
```

## Controls

| Key | Action |
| --- | --- |
| Arrow keys | Fly |
| Space | Zapper (air enemies) |
| B | Blaster bomb (ground targets and the boss's core) |
| Enter | Play again, after game over |

## Working on the tutorial

The tutorial is built with [Hugo](https://gohugo.io/) and the [hugo-book](https://github.com/alex-shpak/hugo-book) theme. To preview it locally:

```bash
make docs
```

or run `hugo server` and open http://localhost:1313/python-xevious/

Pushing to `main` builds and deploys the site to GitHub Pages using `.github/workflows/hugo.yaml`.
