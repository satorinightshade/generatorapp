# Material Systems Research Framework
## Six-Layer Interrogation Map

**Purpose:** Systematic analysis of material systems before code implementation.  
**Principle:** Generative systems are mathematical models of biological processes — not algorithms, not physics simulations.

---

## Framework Layers

For each material system, answer all six layers before writing code.

| Layer | Question | Purpose |
|-------|----------|---------|
| 1 | What biological/physical source phenomenon? | Anchors the model in real-world behavior |
| 2 | What mathematical model captures its logic? | Determines algorithm architecture |
| 3 | How does abstract growth become solid geometry? | Defines 3D construction approach |
| 4 | How does geometry adhere to face mesh surface? | Grounding and surface projection strategy |
| 5 | Where does scale-dependent noise enter? | Micro-variation implementation points |
| 6 | Where can I intervene for aesthetic direction? | Artist override points |

---

## VINE SYSTEM — Complete Analysis

### Layer 1: Source Phenomenon
**Climbing plant growth** — specifically phototropism (growth toward light) and thigmotropism (growth along surfaces). Plants don't grow randomly; they compete for light resources and follow available surfaces. Tendrils seek contact points. Secondary growth (thorns) is a defense response patterned by growth stage.

### Layer 2: Generative Logic
**Space colonization algorithm** (NOT L-system force model)

The force model (IvyGen approach) simulates physics — adhesion force, gravity, random walk. This produces physically plausible but compositionally incoherent results because branches have no goal.

Space colonization models *resource competition*:
- Distribute attractor points across face mesh (represent light/nutrients)
- Each branch tip influences nearby attractors (within radius R)
- Branch grows toward weighted average of its attractors
- Attractors "consumed" (removed) when a branch tip reaches them
- Multiple branches competing for same attractors → natural spacing, coverage, convergence behavior

This is why Houdini's vines look more coherent than IvyGen. The biological logic is correct.

### Layer 3: 3D Construction Architecture
**Tube mesh with taper function + thorn placement pass**

Primary structure:
- Each branch segment: tube mesh (cylinder cross-section, 6-8 sides for printability)
- Taper function: `radius(t) = base_radius * (1 - t * taper_rate)` where t = normalized distance from root
- Branching: radius of child = parent_radius * branch_scale_factor (0.6-0.8)
- Minimum radius threshold: don't generate geometry below printable minimum (~0.4mm)

Thorn placement (separate pass after main structure):
- Sample points along each branch at thorn_spacing intervals
- At each sample: cast thorn geometry perpendicular to branch tangent
- Thorn is tapered cone: `radius(t) = thorn_base * (1 - t)` over thorn_length
- Slight curve: apply bend deformation along thorn axis (15-30°)

### Layer 4: Grounding Techniques
**Surface normal projection + raycasting adhesion**

When a branch tip moves:
1. Project movement vector onto current face's tangent plane (removes normal component)
2. Move tip along projected vector
3. If tip crosses face boundary, find adjacent face via edge adjacency
4. Snap tip to new face's surface via raycasting along face normal

For adhesion (vine wrapping around surface contours):
- At each step, cast ray from tip along face normal direction
- If ray hits mesh within adhesion distance: constrain tip to that distance
- This keeps growth "pressed against" the surface rather than floating

### Layer 5: Micro-Variation Layer
**Scale-dependent noise — structured variation with intentional thresholds**

Global level (preserve):
- Bilateral symmetry: if mesh has left/right, mirror attractor placement
- Density gradient: more growth in compositional focal zones

Per-branch level (vary):
- Taper rate: ±15% variance per branch (`taper_rate * (1 + random(-0.15, 0.15))`)
- Branching angle: ±20° variance from parent direction
- Branch scale factor: ±10% variance

Per-thorn level (vary):
- Spacing: ±25% variance (Poisson distribution preferred over uniform)
- Base radius: ±20% variance
- Curve angle: ±40% variance (thorns pointing in varied directions feels natural)
- Length: ±30% variance

Note: Variation ranges increase down the hierarchy. Branches vary less than thorns. This mirrors biological reality and preserves readability.

### Layer 6: Artistic Override Points
**Where the algorithm yields to aesthetic direction**

1. **Attractor density map** — paint zones of high/low growth density onto face UV space
2. **Thorn density gradient** — control thorn frequency by face region (denser near edges, sparser at center)
3. **Growth inhibition zones** — define face regions where growth is blocked (eyes, lips)
4. **Convergence bias** — weight attractors toward compositional focal points (brow ridge, cheekbones)
5. **Branch thickness multiplier** — global scale control independent of algorithm parameters
6. **Forced termination radius** — set minimum branching radius to control visual weight vs. delicacy

---

## CORAL SYSTEM — Partial Analysis

*Documented separately from vine; less complete*

### Layer 1: Source Phenomenon
**Gray-Scott reaction-diffusion** — chemical interaction between two species producing Turing patterns. Brain coral, maze coral, and spotted patterns are all parameter variations of the same underlying model.

### Layer 2: Generative Logic
Gray-Scott model:
- Two species: U (activator), V (inhibitor)
- `dU/dt = Du∇²U - UV² + F(1-U)`
- `dV/dt = Dv∇²V + UV² - (F+k)V`
- Key parameters: F (feed rate), k (kill rate)
- On mesh: replace ∇² with vertex-neighbor averaging

Working parameters discovered:
- Brain coral: `F=0.035, k=0.065`
- Wide maze: `F=0.022, k=0.051`

### Layer 3: 3D Construction Architecture
*Needs design work* — current implementation has fragmentation problem.

Proposed fix: After reaction-diffusion converges, run connected-component analysis. Keep largest component or top N by volume. This eliminates isolated islands before mesh extraction.

### Layers 4-6: Not Yet Analyzed

---

## FERROFLUID SYSTEM — Framework Skeleton

*Research queue — not yet populated*

### Layer 1: Source Phenomenon
Ferrofluid exposed to magnetic field — spike formation (Rosensweig instability), surface tension vs. magnetic pressure equilibrium.

### Layer 2: Generative Logic
*To research:* What mathematical model best captures spike formation? Options:
- Energy minimization (magnetic + surface tension)
- Particle simulation with magnetic interaction
- Metaball/implicit surface approach
- Voronoi-based spike placement (approximation)

### Layer 3-6: TBD

**Research starting points:**
- Rosensweig instability equations
- "Ferrofluid simulation" in computer graphics literature
- Key visual target: pointed spikes of varying height arranged in quasi-regular pattern, each with a slight curve/lean

---

## Framework Application Notes

- Always complete layers 1-3 before any code
- Layers 4-6 can be refined during development
- When stuck on aesthetics: return to Layer 1 (source phenomenon)
- When stuck on implementation: return to Layer 3 (construction architecture)
- Override points (Layer 6) are not afterthoughts — design them in from the start
