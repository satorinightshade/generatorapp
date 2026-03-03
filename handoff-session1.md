# Handoff Document — Session 1
## Satori Growth Tool v4 Completion

**Date:** February 2026  
**Session focus:** Initial development, aesthetic vocabulary establishment, v4 build  
**Chat:** generator app (session 1)

---

## What Was Built

The Satori Growth Tool v4 — a standalone browser-based HTML/JS application generating procedural organic geometry on a 3D face mesh, outputting binary STL files.

### Three Growth Algorithms Implemented

**Mycelium (Physarum slime mold simulation)**
- Models slime mold trail reinforcement behavior
- Agents traverse face adjacency graph, depositing and following pheromone trails
- Traffic accumulation creates natural thickening: `thickness = base_thickness * (1 + traffic_count * 0.3)`
- Produces network-like tube formations with junction nodes
- **Assessment:** Closest to target aesthetic. Problems: junction spheres oversized (~40% too large), tubes too thick (~30% too thick)

**Coral (Gray-Scott reaction-diffusion)**
- Models chemical reaction-diffusion on mesh vertex grid
- Two chemical species U and V interact with feed/kill rates
- Diffusion via vertex neighbor averaging (adapted from grid Laplacian)
- Working parameters: Brain coral `F=0.035, k=0.065` | Maze structure `F=0.022, k=0.051`
- **Assessment:** Interesting skull-like architectural qualities in close-up. Major problem: fragmentation — isolated geometry islands due to automatic zone definition not enforcing connectivity

**Vine (L-system branching)**
- L-system branching with surface projection
- Seeds from face centroids, direction vectors projected onto surface normal plane
- **Assessment:** Essentially broken. Produces minimal geometry. Needs fundamental rework.

### Batch Presets Generated
Four presets evaluated: **Ritual Object, Parasite, Bloom, Dissolved**

---

## Key Technical Decisions

**Standalone browser tool** — not a Blender addon. Deliberate architectural choice for workflow flexibility. Do not migrate to Blender integration.

**Binary STL output** — direct from browser JS using ArrayBuffer:
```javascript
// Header: 80 bytes + triangle count (4 bytes)
// Per triangle: normal (12 bytes) + 3 vertices (36 bytes) + attribute (2 bytes) = 50 bytes
const buffer = new ArrayBuffer(84 + triangleCount * 50);
```

**Face-based mesh traversal** — agents move face-to-face via adjacency, not vertex-to-vertex. More stable for surface simulation.

**Edge key pattern** — `(min(vi1, vi2), max(vi1, vi2))` for consistent edge identification regardless of traversal direction.

---

## Aesthetic Vocabulary Established

16 reference images provided establishing:
- Thorned vine structures with natural taper
- Mycelium network tubes with junction nodes  
- Goo/drip forms with physical weight
- Biological process aesthetic (not decorative pattern)

**Critical distinction:** These pieces read as ritual objects or biological specimens. Never as costume decoration.

---

## What Needs to Happen Next (v5)

### Priority 1: Vine System Rewrite
The L-system force-model approach is architecturally wrong for the aesthetic. Need to implement space colonization logic:
- Define attractor points distributed across face mesh
- Branches grow toward nearest unclaimed attractors
- Attractors "consumed" when branch reaches them
- This is how Houdini produces coherent vine structures

### Priority 2: Mycelium Refinement  
- Reduce junction sphere radius: multiply by ~0.6
- Reduce tube cross-section radius: multiply by ~0.7
- The network topology is correct — only scale needs adjustment

### Priority 3: Coral Connectivity
- Add connected-component analysis after reaction-diffusion
- Keep only the largest connected component (or top N by size)
- This eliminates the fragmentation without changing the pattern generation

---

## Files from This Session
- `satori-growth-tool-v4.html` — Main tool (add to `/src/`)
- STL batch outputs for four presets (add to `/outputs/`)
- 16 reference images (add to `/reference/`)
