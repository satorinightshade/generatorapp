# Handoff Document — Session 2
## Framework Development + Theoretical Grounding

**Date:** March 2026  
**Session focus:** Theoretical framework, algorithm comparison research, six-layer framework map  
**Chat:** Continuing generator app project (session 2)

---

## What Was Developed

No new code written this session. This was a **research and framework session** establishing the theoretical foundation for all future material system development.

---

## Key Theoretical Discoveries

### Generative Systems as Mathematical Models
The most important reframing from this session:

> Generative systems are best understood as **mathematical models of biological processes** — not pure algorithms, not physical simulations.

This distinction matters because:
- Pure algorithm framing leads to optimizing for technical metrics (coverage, efficiency)
- Physical simulation framing leads to accuracy to physics (wrong goal for art)
- Mathematical model framing asks: "what behavioral logic produces this form?" — correct goal

### Why Houdini's Vines Look Better Than IvyGen
Houdini's space colonization and Blender's IvyGen produce fundamentally different outputs because they model different biological logic:

**IvyGen (force model):**
- Models physics: gravity, adhesion force, random walk
- Result: physically plausible but compositionally incoherent
- Branches don't "know" where they're going

**Houdini (space colonization):**
- Models resource competition: branches grow toward nutrient/light attractors
- Result: structurally coherent network because growth has goal-directed logic
- Branches compete for the same attractors → natural spacing and coverage

**Application to v5 Vine:** Replace force model with attractor-point competition logic.

### Scale-Dependent Noise (Formalized)
The user's manual technique of introducing organic imperfection was identified and named:

**"Broken symmetry with scale dependency"** — maintaining macro-level symmetry while introducing micro-level randomness.

Implementation principle:
- Global/composition level: preserve bilateral or radial symmetry
- Per-element level: vary placement (±N%), scale (±M%), rotation (±K°) independently
- The variation ranges should differ by element type (junction nodes vary more than tube segments)

This is not random noise. It is **structured variation with intentional scale thresholds**.

---

## The Six-Layer Research Framework

Developed for systematic approach to new material systems. See `/docs/framework-map.md` for complete populated document.

| Layer | Question |
|-------|----------|
| 1. Source Phenomenon | What biological/physical process? |
| 2. Generative Logic | What mathematical model? |
| 3. 3D Construction Architecture | How does abstract growth become solid geometry? |
| 4. Grounding Techniques | How does geometry adhere to surface? |
| 5. Micro-Variation Layer | Where does scale-dependent noise enter? |
| 6. Artistic Override Points | Where can I intervene for aesthetic direction? |

### Vine System — Fully Analyzed
Complete framework analysis done for vine system. Key findings:
- Source: phototropism / thigmotropism
- Correct generative logic: space colonization (NOT L-system force model)
- 3D architecture: tube mesh with taper function, thorn placement as separate pass
- Grounding: surface normal projection + raycasting for adhesion
- Micro-variation: taper rate variance, thorn angle variance, branching angle variance
- Override points: attractor density map, thorn density gradient, growth inhibition zones

### Ferrofluid — Framework Structure Started
Next in research queue. Preliminary structure in framework-map.md. Not yet populated.

---

## Documents Generated This Session
1. **Framework Map** (docx + md) — Full six-layer analysis, vine populated, ferrofluid skeleton
2. **Session Transcript** — Complete development arc from implementation to theoretical framework

Both available in `/docs/`.

---

## State Entering v5 Development

### Ready to build:
- Vine v5 with space colonization logic (framework complete, approach validated)
- Mycelium scale refinement (simple parameter adjustment, low risk)

### Needs more research before building:
- Ferrofluid system (framework skeleton only)
- Coral connectivity (approach known but implementation not designed)

### Open questions:
- Should Coral zone definition become a user-tunable parameter rather than automatic?
- What's the right attractor point density for vine coverage on face geometry?
- Does scale-dependent noise need a dedicated UI control or should it be baked into each algorithm?

---

## What to Do First in Next Session

1. Open `satori-growth-tool-v4.html` in browser, verify it loads
2. Open in code editor, locate vine generation function
3. Replace with space colonization implementation per framework analysis
4. Test with Ritual Object preset first (highest branch density, most revealing)
5. Export STL, check in Blender for mesh validity
6. Evaluate against reference images — does it read as organic growth or digital pattern?
