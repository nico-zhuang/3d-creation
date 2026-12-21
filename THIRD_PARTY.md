# Third-party notices

This repository contains only its own skill instructions, scripts and sample
outputs. It does **not** redistribute the engines or their binaries. The
installer downloads or builds them from their upstream projects at the pinned
versions below. Review each project's license before commercial use or
redistribution.

| Project | Pinned version | License | Used for |
|---|---|---|---|
| [Sculta](https://github.com/wrong-nebula/sculta) | npm `sculta-3d@0.4.7` | GPL-3.0-or-later | Parametric mesh modeling, strict geometry checks, GLB/STEP/STL/3MF/SVG export |
| [Bob](https://github.com/Bndrwe/bob) | commit `6cab334b75db8fd564bd75d98e3fb4663a1f584b` | MIT | Path-traced rendering, materials, lights, camera animation |
| Blender | user-installed 5.x | GPL-3.0-or-later | GLB handoff, editable `.blend` scenes, advanced animation |

## Notes

- The Apple Silicon `bob-metal` build is an experimental port, not the formally
  verified upstream release. The validated sample checks are recorded in
  `references/runtime.md`; they are not a proof for arbitrary scenes.
- Sculta is distributed under GPL-3.0-or-later. Invoking it as a separate CLI
  does not by itself decide how its license applies to your distribution of
  derived works. The sample `.sculta` scripts and exported models here are
  authored for this project.
- Bob's MIT license permits redistribution of binaries, but this repo keeps the
  install step separate so provenance and checksums stay traceable.
- Blender is a trademark of the Blender Foundation; this project is not
  affiliated with or endorsed by it.
