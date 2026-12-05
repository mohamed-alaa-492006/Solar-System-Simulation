
"""Ursina based 3D simulation module."""
## What changed?
Added the 3D appearance module (Member 6) for the solar system simulation.

## Files changed
- `3D/appearance_3d.py`

## Implementation notes
- `create_background()` and `create_stars()` for the space background
- `create_sun_light()` and `apply_sun_appearance()` for the sun
- `apply_planet_appearance()` with a color per planet
- `create_saturn_rings()` for Saturn's rings
- `setup_appearance(sun, planets)` applies everything in one call

## Checklist
- [x] I tested the relevant code
- [x] The change follows the module responsibilities and Python style
- [x] This pull request contains only related changes
