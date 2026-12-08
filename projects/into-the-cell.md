---
layout: project
title: "A Magic School Bus Tribute: Into the Cell of an EV"
slug: into-the-cell
permalink: /projects/into-the-cell/
description: "A one-minute animated field trip inside an electric car's battery: BMS, pack, module, cell, and the lithium dendrites growing on the anode. A tribute to The Magic School Bus."
image: /images/projects/into-the-cell-hero.jpg
---

## Why I made this

When I was a kid I used to watch *The Magic School Bus*. A bus shrinks, drives into somewhere you could never go, and suddenly the inside of things makes sense. Now I spend my days on EV batteries, and I kept thinking: I wish that bus could drive into an electric car.

So I made one with Claude. It's not the show's bus, it's our own little shuttle, but the idea is the same: shrink down and take a look.

## The route

1. **EV.** The car is DC fast charging. The battery pack lies flat under the cabin floor.
2. **BMS (Battery Management System).** The pack's brain. It reads every cell's voltage, the current and the temperatures, estimates SOC (State of Charge) and SOH (State of Health), and protects the battery.
3. **Pack.** Modules wired in series to reach roughly 400 V, with a cooling plate, contactors, fuses and high-voltage cables.
4. **Module.** A group of cells joined by busbars, with voltage and temperature sensing wired back to the BMS.
5. **Cell.** Graphite anode on copper foil, NMC cathode on aluminum foil, a porous separator in between, everything soaked in electrolyte. While charging, lithium ions (Li⁺) move from the cathode to the anode.
6. **Anode.** Where things go wrong.

## Why the shuttle gets poked

When a cell is charged too fast, too cold, or late in its life, lithium ions can't slip into the graphite layers quickly enough. Instead they plate onto the anode surface as lithium metal. That plating can grow into sharp, needle-like **dendrites**.

A dendrite that pierces the separator connects the anode and cathode inside the cell: an internal short circuit, which is one of the paths to thermal runaway. That's why the BMS limits charging current, especially in the cold, and why the car at the end of the video is charging a little slower.

The shuttle got away with a bandage. Cells aren't always that lucky.

## How it was made

- Every frame is drawn with code on an HTML canvas, captured with Playwright and encoded with ffmpeg (1920×1080, 30 fps, 57 s).
- The sound effects are synthesized in Python with NumPy and SciPy, and the English subtitles are a WebVTT track you can switch on and off.
- Built together with Claude.

## Notes

- The cell cross-section is an illustration and not to scale. Real electrodes are packed tight, with electrolyte filling the pores, not open space to float in.
- The shuttle and all the artwork are original. This is a personal tribute to a show I loved, and it isn't affiliated with *The Magic School Bus* or its owners.
- License: the video, the subtitles, this page and the [source code](https://github.com/soyounson/soyounson.github.io/tree/master/images/battery/into-the-cell-src) are released under the [MIT License](https://github.com/soyounson/soyounson.github.io/blob/master/LICENSE) (section 3). Feel free to reuse them with credit.
