# Poincaré Sphere — BB84 Polarization States

A Python script that renders a 3-D **Poincaré sphere** annotated with the four
polarization states used in the **BB84 Quantum Key Distribution (QKD)** protocol
(Bennett & Brassard, 1984).

![Poincaré sphere with BB84 states](poincare_bb84.png)

---

## Background

### The Poincaré Sphere

The Poincaré sphere is the standard geometric representation of polarization
states of light. Every point on the surface of the unit sphere corresponds to a
fully polarized state, described by the normalized **Stokes parameters**
(S₁, S₂, S₃):

| Region | Polarization type |
|--------|------------------|
| Equator (S₃ = 0) | Linear polarization |
| North pole (S₃ = +1) | Left circular |
| South pole (S₃ = −1) | Right circular |
| Interior | Partial polarization |

A polarization angle θ in physical space maps to an angle of **2θ** on the
sphere, so orthogonal polarizations appear as **antipodal points**.

### BB84 Protocol

BB84 encodes quantum bits into the polarization of single photons using **two
mutually unbiased bases**:

| State | Polarization | Basis | Bit | Stokes (S₁, S₂, S₃) |
|-------|-------------|-------|-----|----------------------|
| \|H⟩ | 0°  | Z | 0 | (+1,  0,  0) |
| \|V⟩ | 90° | Z | 1 | (−1,  0,  0) |
| \|+⟩ | 45° | X | 0 | ( 0, +1,  0) |
| \|−⟩ | 135° | X | 1 | ( 0, −1,  0) |

All four states lie on the **equator** of the Poincaré sphere, equally spaced
by 90°. The two bases (Z and X) are orthogonal great circles of the sphere,
which is the geometric expression of their mutual unbiasedness.

**Protocol summary:**

1. **Alice** prepares each photon randomly in one of the four states above.
2. **Bob** measures each photon in a randomly chosen basis (Z or X).
3. Alice and Bob publicly compare which **basis** they used (not the bit values).
4. They discard measurements where their bases differed — the remaining bits
   form the **raw key**.
5. Any eavesdropper (Eve) is detectable: intercepting a photon and re-sending
   it disturbs the quantum state, raising the **Quantum Bit Error Rate (QBER)**
   to ≥ 25 %, which Alice and Bob can detect during error estimation.

---

## Features

- 3-D interactive Poincaré sphere rendered with `matplotlib`
- The four BB84 states plotted as labelled, colour-coded points on the equator
- Great circles for each measurement basis (Z and X), drawn as dashed arcs
- Geodesic arcs connecting antipodal state pairs within each basis
- Equatorial projections (drop lines + cross markers) for spatial clarity
- Labelled Stokes axes S₁, S₂, S₃ with directional arrows
- Informational side panel: state table, protocol steps, and Stokes note
- Output saved to `poincare_bb84.png` (150 dpi) automatically

---

## Requirements

- Python 3.8+
- [NumPy](https://numpy.org/) ≥ 1.21
- [Matplotlib](https://matplotlib.org/) ≥ 3.5

Install dependencies with:

```bash
pip install numpy matplotlib
```

---

## Usage

```bash
python poincare_bb84.py
```

The script opens an interactive Matplotlib window and saves the figure to
**`poincare_bb84.png`** in the working directory.

---

## Code Structure

```
poincare_bb84.py
│
├── Constants & theme         # Colour palette, opacity, and font settings
│
├── BB84 state definitions    # List of dicts: Stokes coords, basis, bit, marker
│
├── Geometry helpers
│   ├── sphere_surface()      # Parametric (X, Y, Z) mesh of the unit sphere
│   ├── great_circle()        # Points of an arbitrary great circle by normal vector
│   ├── arc_between()         # Geodesic arc between two surface points
│   └── draw_arrow()          # Labelled quiver arrow for Stokes axes
│
├── Plot layers
│   ├── plot_sphere()         # Translucent sphere surface
│   ├── plot_grid()           # Meridians, parallels, and highlighted equator
│   ├── plot_axes()           # S₁, S₂, S₃ arrows
│   ├── plot_base_great_circles()  # Dashed great circles for bases Z and X
│   ├── plot_arc_pairs()      # Geodesic arcs between |H⟩↔|V⟩ and |+⟩↔|−⟩
│   ├── plot_states()         # Scatter points, glow halos, labels, projections
│   └── plot_legend()         # Basis and bit legend
│
├── configure_3d()            # View angle, axis limits, pole labels
├── plot_info_panel()         # Side panel: table + protocol description
└── main()                    # Assembles figure, saves PNG, shows window
```

---

## Customisation

All visual parameters are declared as module-level constants at the top of the
script, making theme changes straightforward:

```python
# Background and sphere
BG       = "#FFFFFF"   # figure background colour
SPHERE_C = "#DDEEFF"   # sphere fill colour
SPHERE_A = 0.30        # sphere opacity (0–1)

# Basis colours
COLOR_Z  = "#0077CC"   # Base Z  (|H⟩ and |V⟩)
COLOR_X  = "#CC3300"   # Base X  (|+⟩ and |−⟩)
```

The viewing angle can be adjusted in `configure_3d()`:

```python
ax.view_init(elev=22, azim=38)   # elevation and azimuth in degrees
```

To add new polarization states, append an entry to the `BB84` list:

```python
BB84.append(dict(
    label=r"$|R\rangle$", angle="—",
    xyz=np.array([0., 0., 1.]),    # north pole = left circular
    base="C", bit=0, color="#228B22", marker="s"
))
```

---

## Output

| Property | Value |
|----------|-------|
| Format | PNG |
| Resolution | 150 dpi |
| Filename | `poincare_bb84.png` |
| Figure size | 12 × 9 inches |

---

## Reference

> C. H. Bennett and G. Brassard, "Quantum cryptography: Public key distribution
> and coin tossing," *Proceedings of the IEEE International Conference on
> Computers, Systems and Signal Processing*, Bangalore, India, pp. 175–179,
> 1984.

---
