---
layout: post
title: "Into the Cell: a tiny shuttle's ride through an EV battery"
section: battery
date: 2026-12-08 23:00:00 +0900
permalink: /into-the-cell/
description: "A one-minute animated field trip inside an electric car's battery: BMS, pack, module, cell, and the lithium dendrites growing on the anode. Inspired by The Magic School Bus."
image: /images/battery/into-the-cell.jpg
thumb: /images/battery/into-the-cell.jpg
tagline: "A one-minute field trip from the BMS down to the lithium dendrites on the anode."
summary: "I grew up watching The Magic School Bus and always wished that bus could drive into an electric car. So I made a short animated trip with Claude: a tiny shuttle shrinks, travels through the BMS, pack, module and cell, floats in the electrolyte, and gets poked by a lithium dendrite on its way out."
tags: [Video, BMS, Li-ion cell, Dendrites, Battery safety]
excerpt: "A tiny shuttle shrinks, drives into an EV and travels BMS, pack, module, cell, all the way to the lithium dendrites growing on the anode."
---

<video controls playsinline preload="metadata" poster="/images/battery/into-the-cell-poster.jpg">
  <source src="/images/battery/into-the-cell.mp4" type="video/mp4">
  <track kind="subtitles" src="/images/battery/into-the-cell.en.vtt" srclang="en" label="English" default>
  Your browser can't play this video. <a href="/images/battery/into-the-cell.mp4">Download the MP4</a>.
</video>

When I was a kid I used to watch *The Magic School Bus*. A bus shrinks, drives into somewhere you could never go, and suddenly the inside of things makes sense. Now I spend my days on EV batteries, and I kept thinking: I wish that bus could drive into an electric car.

So I made one with Claude. It's not the show's bus, it's our own little shuttle, but the idea is the same: shrink down and take a look.

### The route

1. **EV.** The car is DC fast charging. The battery pack lies flat under the cabin floor.
2. **BMS (Battery Management System).** The pack's brain. It reads every cell's voltage, the current and the temperatures, estimates SOC (State of Charge) and SOH (State of Health), and protects the battery.
3. **Pack.** Modules wired in series to reach roughly 400 V, with a cooling plate, contactors, fuses and high-voltage cables.
4. **Module.** A group of cells joined by busbars, with voltage and temperature sensing wired back to the BMS.
5. **Cell.** Graphite anode on copper foil, NMC cathode on aluminum foil, a porous separator in between, everything soaked in electrolyte. While charging, lithium ions (Li⁺) move from the cathode to the anode.
6. **Anode.** Where things go wrong.

### Why the shuttle gets poked

When a cell is charged too fast, too cold, or late in its life, lithium ions can't slip into the graphite layers quickly enough. Instead they plate onto the anode surface as lithium metal. That plating can grow into sharp, needle-like **dendrites**.

A dendrite that pierces the separator connects the anode and cathode inside the cell: an internal short circuit, which is one of the paths to thermal runaway. That's why the BMS limits charging current, especially in the cold, and why the car at the end of the video is charging a little slower.

The shuttle got away with a bandage. Cells aren't always that lucky.

### Notes

- The cell cross-section is an illustration and not to scale. Real electrodes are packed tight, with electrolyte filling the pores, not open space to float in.
- The whole video, including the sound effects and subtitles, was generated with code (HTML canvas frames, synthesized audio, ffmpeg).
- The shuttle and all the artwork are original. This is a personal tribute to a show I loved, and it isn't affiliated with *The Magic School Bus* or its owners.
- License: this post, the video, the subtitles and the [source code](https://github.com/soyounson/soyounson.github.io/tree/master/images/battery/into-the-cell-src) are released under the [MIT License](https://github.com/soyounson/soyounson.github.io/blob/master/LICENSE) (section 3). Feel free to reuse them with credit.
