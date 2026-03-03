# Satori Growth Tool

Standalone browser-based procedural organic geometry generator for 3D-printable mask art.  
**Artist:** Satori Nightshade, New Orleans  
**Output:** Binary STL files for resin printing (Siraya Blu)

## Quick Start

1. Open `src/satori-growth-tool-v4.html` in a browser
2. Adjust parameters in the sidebar
3. Click Generate
4. Download STL
5. Validate: `python scripts/validate_stl.py outputs/your-file.stl`
6. Import to Blender for review

## Current Version: v4

Three growth modes: **Mycelium** | **Coral** | **Vine**  
Four batch presets: **Ritual Object** | **Parasite** | **Bloom** | **Dissolved**

## Development Docs

See `/docs/` for:
- `handoff-session1.md` — v4 build completion notes
- `handoff-session2.md` — Framework development + theoretical grounding
- `framework-map.md` — Six-layer material systems research framework

## v5 Development Priorities

1. Vine: replace force model with space colonization (attractor competition)
2. Mycelium: reduce junction sphere scale ~40%, tube radius ~30%
3. Coral: add connected-component analysis to fix fragmentation

See `CLAUDE.md` for full context.
