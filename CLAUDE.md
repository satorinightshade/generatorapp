# CLAUDE.md — Satori Growth Tool

## Who I Am

I am **Satori Nightshade**, a trans woman artist based in New Orleans. I create biomorphic wearable art — primarily masks and organic sculptural forms — for STL marketplaces. My work is characterized by a **ritual aesthetic** rather than decorative costume sensibility. Pieces are described as "simultaneously organic and constructed." I specialize in resin printing with **Siraya Blu** and procedurally-generated organic geometry.

My core aesthetic vocabulary:
- Thorned vine structures with natural taper and node complexity
- Network-like tube formations with junction nodes (think mycelium, slime mold)
- Goo/drip forms with substantial weight and physical presence
- Biomorphic surfaces that read as biological process, not decoration

I am **highly skilled in Blender** including complex Geometry Nodes workflows. I use **Nomad Sculpt** for organic modeling. I do NOT have access to Houdini (cost/compute constraints). My development environment is browser-based HTML/JS tools and Python scripting.

---

## The Project

**The Satori Growth Tool** is a standalone browser-based application that generates procedural organic geometry on 3D face mesh surfaces for 3D printing. It outputs STL files directly from the browser.

The tool is the primary creative pipeline. It is NOT a Blender addon or plugin. The standalone browser approach is a deliberate architectural decision — preserve it.

### Current State: v4 (active), v5 in development

**Three integrated growth algorithms:**

| Mode | Algorithm | Status | Notes |
|------|-----------|--------|-------|
| **Mycelium** | Physarum slime mold simulation | Closest to target aesthetic | Junction spheres too large, tubes too thick |
| **Coral** | Gray-Scott reaction-diffusion | Promising skull/architectural quality | Fragmentation due to automatic zone definition |
| **Vine** | L-system branching | Underperforming | v5 development focus |

**Batch presets:** Ritual Object, Parasite, Bloom, Dissolved

### v5 Development Priorities (in order)
1. Vine system rewrite — currently produces minimal geometry, needs fundamental rework
2. Mycelium refinement — reduce junction sphere scale, reduce tube thickness
3. Coral fragmentation fix — improve zone connectivity

---

## Aesthetic Principles (Critical for any generative work)

### The Core Distinction
These are **not decorative patterns on a surface**. They are **biological processes made physical**. Every algorithmic decision should ask: "does this read as something that *grew*?"

### Scale-Dependent Noise (My Signature Technique)
Maintain **macro-level symmetry** while introducing **micro-level randomness** in placement, orientation, and scale. This is not random noise — it is:
- Macro: bilateral or radial symmetry preserved at composition level
- Micro: individual element placement/scale/rotation varies organically

This serves both aesthetic authenticity and compositional coherence. Never apply uniform randomness across all scales.

### Reference Aesthetic Vocabulary
See `/reference/` directory for the 16 source images provided in Session 1. These ground all technical decisions. When uncertain about a visual direction, refer back to these.

---

## Technical Architecture

### STL Generation (Python/Browser)
- Binary STL format: precise byte packing with Python's `struct` module
- Little-endian format: `struct.pack_into('<fff', buffer, offset, x, y, z)` for vertices
- Header: `struct.pack_into('<I', buffer, 80, triangle_count)` 
- **Always validate triangle count matches buffer size before output**

### Mesh Topology
- Vertex neighbor lists and face adjacency via edge mapping
- Edge keys: `(min(vi1, vi2), max(vi1, vi2))` — sorted pairs, consistent traversal direction
- Face-to-face agent movement more reliable than vertex-based for surface simulation

### Mycelium (Physarum) Parameters
- Agent movement via face adjacency: `faceAdj[face_index * 3 + edge_index]`
- Traffic reinforcement: `thickness = base_thickness * (1 + traffic_count * 0.3)`
- Target refinement: reduce base sphere radius at junctions ~40%, reduce tube radius ~30%

### Coral (Gray-Scott) Parameters
- Diffusion via vertex neighbor averaging (not grid-based Laplacian)
- Brain coral pattern: `F=0.035, k=0.065`
- Maze/wide structure: `F=0.022, k=0.051`
- Fragmentation fix direction: improve zone boundary detection before mesh extraction

### Vine (L-System) Parameters
- Seed from face centroids
- Direction vectors projected onto surface normal plane (prevents floating geometry)
- v5 target: implement proper space colonization logic (Houdini-style attractor points)
- Key insight: Houdini's space colonization produces more coherent outputs than force-model approaches because it models biological logic (growth toward resources) rather than physics

---

## Research Framework (Six Interrogation Layers)

For each new material system, I apply this framework before writing any code. See `/docs/framework-map.md` for the full populated document.

1. **Source Phenomenon** — What biological/physical process is being modeled?
2. **Generative Logic** — What mathematical model captures its behavior?
3. **3D Construction Architecture** — How does abstract growth become solid geometry?
4. **Grounding Techniques** — How does geometry adhere to the face mesh surface?
5. **Micro-Variation Layer** — Where does scale-dependent noise enter?
6. **Artistic Override Points** — Where can I intervene to push toward my aesthetic?

**Next in research queue: Ferrofluid** — preliminary framework structure exists in framework-map.md

---

## How I Work

- **Iterative versioned development** with handoff documents between sessions
- **Overnight autonomous builds** followed by user review and targeted refinement
- I review outputs in **Blender** — always export valid STL that imports cleanly
- Batch generation across presets to evaluate algorithm behavior range
- When I say "this reads too decorative" or "too clunky" — trust that aesthetic judgment over technical metrics

### Communication Style
- Be direct and technical. I'm not a beginner.
- When proposing solutions, lead with the approach, not the explanation.
- If something is architecturally wrong, say so clearly before proposing a fix.
- I prefer one focused autonomous build session over iterative back-and-forth when the scope is clear.

---

## File Structure

```
satori-growth-tool/
├── CLAUDE.md                    # ← You are here
├── README.md                    # Project overview
├── src/
│   ├── satori-growth-tool-v4.html   # Current production tool
│   └── satori-growth-tool-v5.html   # In development
├── docs/
│   ├── handoff-session1.md      # Session 1 handoff (v4 completion)
│   ├── handoff-session2.md      # Session 2 handoff (framework + theory)
│   ├── framework-map.md         # Six-layer research framework (vine + ferrofluid)
│   └── dev-transcript.md        # Full session development arc
├── reference/
│   ├── README.md                # Reference image index
│   └── [16 reference images]    # Add manually — see reference/README.md
├── outputs/
│   └── [STL batch outputs]      # Generated files land here
└── scripts/
    └── validate_stl.py          # STL validation utility
```

---

## What "Done" Looks Like

A successful piece:
- Reads as biological process, not digital pattern
- Has physical weight and presence (not wispy or thin)
- Would make sense as a ritual object or biological specimen
- Imports cleanly into Blender with no mesh errors
- Prints successfully in Siraya Blu resin

A successful algorithm:
- Produces variation across the four presets that feels meaningfully different
- Responds to face geometry (eyes, nose, brow) in ways that feel intentional
- Can be tuned via exposed parameters without breaking structural integrity
