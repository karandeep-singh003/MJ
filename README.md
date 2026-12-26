# MJ, the four o'clock can

A demo website for an invented drink brand. The company, address, licence number, phone, price and nutrition values are made up. The form does not send or save anything.

## Open it
Double-click `START MJ.command`, or run `npm run dev` and open http://localhost:5200.
`npm run build` writes the finished site to `dist/`.

## Where things are
- `index.html`, `src/style.css`: the words and the layout
- `src/main.js`: what happens while you scroll
- `src/town.js`: the 3D town, its light, the lanterns and the camera. `src/town-path.json` is the camera's route
- `src/cold.js`: the cold drops on the cans
- `src/wall.js`: the wall behind the cans, with real shadows and a different thing of the roof per flavour
- `src/sky.js`: the skies, painted by the canvas because page gradients made the scroll stutter
- `src/stage.js`: cans, kites and threads
- `legal.html`, `terms.html`, `privacy.html`: made by `npm run pages`

## Change the 3D (Blender)
- `studio/town_plan.py` says which house stands where, `studio/town.py` builds them
- `npm run town` builds the town, bakes day and night light and packs it for the page (about 6 minutes, Blender opens in its own window)
- `studio/can.py`, `kite.py`, `sugar.py`: the can, the kites and the sugar cubes
- `npm run labels`: the six labels. `npm run type`: the MJ Block font
- `studio/old-town/`: the first, flat version of the town. The site does not use it

## Check it
With the site running: `node tools/use.mjs` uses the page like a visitor, `node tools/speed.mjs` measures how smoothly it runs.
