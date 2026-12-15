# Same Face: A Reusable AI Image Formula

A small program that writes one reusable AI image formula to `/output/entry.txt`.

The formula locks three things at once — one named character's face, the
photographic style, and the light — then shows the same character in three
scenes and ends with a pass/fail quality checklist.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## How to use the formula

Paste the FACE and STYLE+LIGHT locks verbatim into every prompt and change
only the bracketed slots (`scene`, `pose`, `wardrobe`, `camera`), each with a
default that is safe to keep. Keep the same reference image and seed across a
set so likeness, palette and light direction hold. Run the CHECK line over
every render: it is all-yes or re-roll. On a fail, re-roll the scene/pose
slots — never edit the locks, or the set drifts.

To reuse the formula for a different person, swap the FACE block for new
concrete features (face shape, eye spacing, brow, nose, mouth, skin, hair)
and keep the template, light and checklist unchanged.
