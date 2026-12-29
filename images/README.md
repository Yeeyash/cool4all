# Images & CAD Renders

Drop real build photos and CAD renders in this folder using the standardized filenames below so relative links across `README.md` and `docs/` stay clean and organized.

> **Status:** No real photos or CAD renders are committed yet. Avoid embedding missing image files so Markdown pages never display broken image icons. Uncomment placeholder embeds below only after uploading the matching file.

## Planned Asset Checklist (`TODO`)

| Filename | Type | Status | What It Should Show |
| :--- | :--- | :---: | :--- |
| `bench-layout-v0.jpg` | Photo | `TODO` | Full `v0` submerged-fin test rig layout on dry bench (tank, heatsink, VMG Gold SMPS, tubing) |
| `pump-closeup.jpg` | Photo | `TODO` | Unlabelled `3V–6V DC` white mini submersible pump closeup showing side outlet (`~7.5 mm OD`) & bare red/black leads |
| `smps-wiring-closeup.jpg` | Photo | `TODO` | Close-up of VMG Gold `12V 10A` SMPS 3-screw AC (`L/N/Earth`) vs 4-screw DC (`+V/-V`) terminations (unplugged) |
| `cnc-block-exploded-render.png` | CAD Render | `TODO` | Exploded Autodesk Fusion render: `WaterBlock_Lid`, brass barbs, `48×2` O-ring, `M3×12` bolts, `WaterBlock_Base` |
| `fusion-wireframe-channels.png` | CAD Screenshot | `TODO` | Top-down Fusion view showing `3× 10 mm` serpentine channels, `3 mm` ribs, `R2.5` fillets, and O-ring groove |
| `assembled-leak-test.jpg` | Photo | `TODO` | Assembled `v1` CNC water block running 15–30 min leak test on dry paper towels (before mounting on Peltier) |
| `mattress-coil-setup.jpg` | Photo | `TODO` | Clear silicone tubing coiled on mattress with reservoir positioned at bedside height |

## Adding Images to `README.md`

Once a real file is added here, replace the corresponding HTML comment in [README.md](../README.md) with a clean relative embed, for example:

```markdown
![Exploded view of the 2-piece CNC aluminum water block](images/cnc-block-exploded-render.png)
```

Keep image sizes reasonable (`< 2 MB` each; JPEG for photos, PNG for CAD screenshots/renders) and check that no personal metadata, addresses, or unrelated items appear in frame.
