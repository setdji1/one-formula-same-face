import os

# One reusable image formula: face, style and light locks that never change,
# a slotted template, the same character in three scenes, and a pass/fail check.
# Kept under the 1000-character gate; every line carries a lock or a check.
ENTRY = """SAME FACE: locks verbatim, edit [slots] only; same reference+seed.
FACE Mara Vell,34: heart face,narrow chin,high cheekbones; wide-set almond hazel eyes,left narrower; straight low brows; slim upturned nose; full lower/thin upper lip; olive skin,pores,freckles; mole under LEFT cheekbone; centre-part black jaw-bob,hairline.
STYLE+LIGHT: photoreal editorial,85mm f/2.8,fine grain,no filter; teal shadows/amber skin/one red accent; warm 3200K soft key left 45°,teal rim behind-right,soft contrast.
TEMPLATE '[FACE]+[STYLE+LIGHT], [scene=rainy café], [pose=¾, eyes to lens], [wardrobe=green coat], [camera=waist-up]; neg:new person,moved mole,extra fingers,plastic skin'
SCENES 1 café, green coat, cup 2 night market, red scarf, laughing back 3 rooftop dawn, denim, arms crossed; same mole/bob/freckles/light.
CHECK all-yes or re-roll [scene/pose], never locks: mole left? left eye narrower? freckles+pores? bob+hairline? warm-left/teal-right? teal/amber/one-red? fingers right? REUSE swap FACE only."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
