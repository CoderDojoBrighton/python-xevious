---
title: Introduction
type: docs
---

# Pygame Zero: Sky Raider Tutorial

Pygame Zero is a wrapper around Pygame, a popular Python game engine. The advantage of Pygame Zero is that it presents a very simple and streamlined interface, meaning it takes very little work to make complete games.

The features in Pygame Zero are very similar to those found in Scratch, and are designed for programmers with no experience in text-based coding.

<img src="/python-xevious/part-4/final_snow.webp" alt="Sky Raider: bombing the boss" style="width:240px;"/>

In this tutorial we'll make Sky Raider, a scrolling shooter that plays like the 1983 arcade game Xevious. Your fighter flies over forests, deserts and snowfields while the ground scrolls past underneath.

The big idea in Xevious is that you have **two weapons**:

- **The Zapper** (SPACE) shoots enemies flying in the air.
- **The Blaster** (B) drops a bomb on targets on the ground. A sight floats in front of your ship and turns red when a target is inside it. That's when you bomb!

Air enemies can't be bombed and ground enemies can't be zapped, so you have to use both. At the end of every Area a huge flying fortress arrives, and you have to bomb its glowing core to win.

The game is split into four parts:

- **Part 1** - your ship, the scrolling ground and the Zapper
- **Part 2** - spinning flyers, explosions, a score, tanks and the Blaster
- **Part 3** - enemies that shoot back, lives, game over and a high score
- **Part 4** - Areas that get harder, an end-of-Area boss, and more sounds

Most steps end with something to try, so you can press **Play** and watch your game grow.

## Getting set up

See https://codewith.mu/en/download for download links and instructions for installing Mu on your platform.

The Mu installer also installs Pygame and Pygame Zero.

If you have any trouble installing Mu, as a fallback you can download PortaMu from that same page. You don't need a pen drive as the website suggests. PortaMu will simply run anywhere without being installed. Just download and unzip it onto your desktop.

It is not a good idea to run the portable and the fully installed version of Mu on the same system, as they can sometimes interfere with each other and break both installations.

## Launching Mu

The first time you start Mu you might be asked which mode you want to work in. For this project you will be using Pygame Zero. If you already have Mu open in a different mode you can switch using the mode button in the top left.

If you use a different editor instead of Mu, put `import pgzrun` at the very top of your program, and `pgzrun.go()` as the very last line.

## Assets

This game uses pictures and sounds. You can download them all in one go here: [sky-raider-assets.zip](/python-xevious/sky-raider-assets.zip). The first page of Part 1 tells you where to put them.

## How to read the code boxes

Type in everything you see in the code boxes. Python cares about the spaces at the start of each line, so keep the indenting exactly the same. Lines starting with `#` are notes for humans, and the computer ignores them.

When a step says **Change** or **Replace**, edit the code you already have rather than adding a second copy. The **Starting Point** pages are just for checking your code, so you don't need to type them in.
