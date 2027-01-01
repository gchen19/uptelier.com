---
order: 3
title: "View KiCad, STEP and GDS files from AI agents"
heading: Look at the CAD, PCB and chip files your AI agent makes
description: "Open the STEP parts, KiCad boards, Gerbers, FPGA floorplans and GDS layouts your AI coding agent makes, in a phone browser, and mark up what should change."
summary: STEP, KiCad, Gerber, FPGA floorplans and GDS in a phone's browser, and how to send a marked-up view back.
lede: "An agent can write a bracket, a board or a chip layout, and a chat can't show you any of them. Uptelier opens the file itself in your browser, on a phone or a computer, lets you draw on it, and sends that back to the agent."
checked: "Uptelier 1.0.0 on January 1, 2027"
last_modified_at: 2027-01-01
---
## How a review goes

1. The agent writes a file and names it in its message. The name is a link. Tap it.
2. Turn the part, switch layers, zoom in, measure.
3. Tap **Ask**. Draw an arrow on the view and write what should change. The agent gets your words, the picture, the file's path and what was on screen, such as the sheet or the layers.
4. When the agent has written the new file, the open view changes in place and keeps its camera and layers.

{% include recording.html id="board" %}

## Mechanical parts

**STEP, IGES, BREP, FreeCAD, STL, 3MF, OBJ, PLY and glTF.** Turn the part, cut a section, measure, and hide or isolate the parts of an assembly. A closed solid also shows its volume. A FreeCAD file shows the shapes saved in it; nothing is recomputed. DXF drawings and G-code toolpaths open too.

## Schematics and boards

**KiCad 6 and later.** The schematic's sheets and the board's layers, nets and footprints, from the KiCad files themselves. **Gerber and drill files**, or the zip you would send to the factory, open as the finished board, both sides.

## FPGA designs

**Floorplans from nextpnr, Vivado and Quartus**, with the slowest paths drawn on the chip. They take one more command in your build: an option for nextpnr, a script for the other two. [How to make them](https://github.com/gchen19/uptelier/blob/main/docs/files.md#what-opens). Yosys netlists open as a schematic. Timing reports and logs open with the worst paths and the first error on top.

## Chip layouts

**GDS, OASIS, LEF and DEF.** From the whole die down to single wires, by layer and cell, with KLayout's colors if the `.lyp` file is beside it. KLayout's rule-check (DRC) results are shown on the layout. A LibreLane run has a page of its own.

{% include recording.html id="chip" %}

## Waveforms and curves

**VCD and FST** with cursors and analog curves. **Touchstone** files with a Smith chart, and **SPICE raw** files.

## What doesn't open, and what to ask for instead

| File | Ask the agent for |
|---|---|
| SolidWorks, Inventor, Fusion, Parasolid, JT | STEP |
| Altium, Eagle projects | Gerber, or an import into KiCad |
| DWG | DXF |
| IFC | GLB |
| FEA and VTK results | A PNG or GLB |
| HDF5, MAT | CSV or a PNG |

[Every extension](https://github.com/gchen19/uptelier/blob/main/docs/files.md#what-opens), and the [size limits](https://github.com/gchen19/uptelier/blob/main/docs/limitations.md#size-limits): 20 MiB for KiCad files, 80 MB for STEP.

## Questions

### Are my designs uploaded anywhere?

Not to look at them. Your computer sends the file to your browser over your private network, and the browser draws it. When you tap **Ask**, the picture and your words go to your agent, and so to its model provider, like anything else you send it.

### Can I edit the design in Uptelier?

No. The viewers only show. The agent makes the change, or you do in KiCad, FreeCAD or KLayout.

### I only want to open one file on my phone. Is this the right tool?

Probably not. A viewer app is quicker to set up. Uptelier is for the files your agents keep changing on your own computer.

### What lets an agent make these files?

Other tools. We also make [SilkRein](https://www.silkrein.com/), which gives an agent KiCad, and [AnkusDrive](https://www.ankusdrive.com/), which gives it FreeCAD. Uptelier needs neither: it opens what any tool has written.
