---
title: "BatteReverse: an integrated station for dismantling and sorting EV batteries"
date: 2026-10-27
permalink: /posts/2026/10/battereverse-dismantling-station/
header:
  og_image: posts/battereverse/dismantling-station.jpg  # social preview when the link is shared
  teaser: posts/battereverse/dismantling-station.jpg    # thumbnail in the blog list
tags:
  - BatteReverse
  - EV batteries
  - robotics
  - computer vision
  - recycling
---

Dismantling electric-vehicle batteries with robots is hard for a simple reason: no two battery packs are built the same way, so there is no single routine that works across manufacturers. In the BatteReverse project, our team at [Eurecat](https://eurecat.org/) built an integrated prototype station that adapts to each pack instead. My contribution was the perception system and the AI-based screw detection.

How the station works:

- **Inspection.** Each pack is scanned with RGB-D and thermal sensors to assess its condition.
- **Screw detection.** An AI model locates every internal screw and maps it by type and geometry, so the robot knows where to go and what it is dealing with.
- **Robotic unscrewing.** A collaborative robot follows that map and removes the screws one by one, adapting to the specific pack.
- **Safety first.** If a pack turns out to be critically damaged, the robot stops and the pack is sent to safe recycling.
- **Traceability.** Every step is logged on the project's Battery Data Space (BDS) platform, so each module can be traced and routed either to a second life or to recycling.

A video of the cobot at work is in the [original BatteReverse post on LinkedIn](https://www.linkedin.com/posts/battereverse_integrated-prototype-of-dismantling-and-sorting-activity-7520772003214086144-479N).
