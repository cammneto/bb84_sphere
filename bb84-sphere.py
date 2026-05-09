"""
Esfera de Poincaré - Protocolo BB84 (QKD)
Distribuição Quântica de Chaves via Polarização da Luz

Requisitos:
    pip install numpy matplotlib

Uso:
    python poincare_bb84.py
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d import Axes3D          # noqa: F401

# Parâmetros visuais globais  (tema claro / fundo branco)

BG       = "#FFFFFF" #Background
SPHERE_C = "#DDEEFF"
SPHERE_A = 0.30
GRID_C   = "#AABBCC"
GRID_A   = 0.55

COLOR_Z  = "#0077CC"   # azul  – base Z (H/V)
COLOR_X  = "#CC3300"   # vermelho – base X (+/−)
COLOR_AX = "#222222"   # cinza escuro – eixos
GLOW_A   = 0.20

TEXT_MAIN  = "#111111"
TEXT_SEC   = "#445566"
TEXT_MUTED = "#778899"

# 1. Definição dos estados BB84 na esfera de Poincaré

BB84 = [
    dict(label=r"$|H\rangle$", angle="0°",
         xyz=np.array([ 1.,  0.,  0.]),
         base="Z", bit=0, color=COLOR_Z, marker="o"),
    dict(label=r"$|V\rangle$", angle="90°",
         xyz=np.array([-1.,  0.,  0.]),
         base="Z", bit=1, color=COLOR_Z, marker="^"),
    dict(label=r"$|+\rangle$", angle="45°",
         xyz=np.array([ 0.,  1.,  0.]),
         base="X", bit=0, color=COLOR_X, marker="o"),
    dict(label=r"$|-\rangle$", angle="135°",
         xyz=np.array([ 0., -1.,  0.]),
         base="X", bit=1, color=COLOR_X, marker="^"),
]

# 2. Funções auxiliares de geometria

def sphere_surface(n=150):
    u = np.linspace(0, 2*np.pi, n)
    v = np.linspace(0, np.pi, n//2)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones_like(u), np.cos(v))
    return x, y, z


def great_circle(normal, n=300):
    normal = normal / np.linalg.norm(normal)
    arb = np.array([0.,0.,1.]) if abs(normal[2]) < 0.9 else np.array([1.,0.,0.])
    e1 = np.cross(normal, arb); e1 /= np.linalg.norm(e1)
    e2 = np.cross(normal, e1);  e2 /= np.linalg.norm(e2)
    t  = np.linspace(0, 2*np.pi, n)
    pts = np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2)
    return pts[:,0], pts[:,1], pts[:,2]


def arc_between(p1, p2, n=80):
    normal = np.cross(p1, p2)
    if np.linalg.norm(normal) < 1e-9:
        t = np.linspace(0,1,n)
        pts = np.outer(t, p2) + np.outer(1-t, p1)
        pts /= np.linalg.norm(pts, axis=1, keepdims=True)
        return pts[:,0], pts[:,1], pts[:,2]
    normal /= np.linalg.norm(normal)
    e1 = p1/np.linalg.norm(p1)
    e2 = np.cross(normal, e1); e2 /= np.linalg.norm(e2)
    angle = np.arccos(np.clip(np.dot(p1, p2), -1, 1))
    t = np.linspace(0, angle, n)
    pts = np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2)
    return pts[:,0], pts[:,1], pts[:,2]


def draw_arrow(ax, direction, length=1.25, color=COLOR_AX, lw=1.4, label=""):
    d = direction/np.linalg.norm(direction)*length
    ax.quiver(0,0,0, d[0],d[1],d[2], color=color, linewidth=lw,
              arrow_length_ratio=0.10, alpha=0.90)
    off = direction/np.linalg.norm(direction)*(length+0.10)
    ax.text(off[0],off[1],off[2], label, color=color, fontsize=9,
            ha="center", va="center", fontweight="bold")


# 3. Montagem da figura

def build_figure():
    fig = plt.figure(figsize=(12, 9), facecolor=BG)
    fig.suptitle(
        "Esfera de Poincaré  --  Estados de Polarização do Protocolo BB84",
        color=TEXT_MAIN, fontsize=14, fontweight="bold", y=0.97)
    ax3d = fig.add_axes([0.00, 0.04, 0.68, 0.90], projection="3d")
    ax_tb = fig.add_axes([0.67, 0.06, 0.32, 0.84])
    ax3d.set_facecolor(BG)
    ax3d.set_axis_off()
    return fig, ax3d, ax_tb


def plot_sphere(ax):
    x,y,z = sphere_surface()
    ax.plot_surface(x,y,z, color=SPHERE_C, alpha=SPHERE_A,
                    linewidth=0, antialiased=True, zorder=0)


def plot_grid(ax):
    for lon in np.linspace(0, np.pi, 7)[1:-1]:
        t = np.linspace(0, 2*np.pi, 200)
        ax.plot(np.sin(t)*np.cos(lon), np.sin(t)*np.sin(lon), np.cos(t),
                color=GRID_C, lw=0.5, alpha=GRID_A)
    for lat in np.linspace(-np.pi/2, np.pi/2, 7)[1:-1]:
        t = np.linspace(0, 2*np.pi, 200)
        r = np.cos(lat)
        ax.plot(r*np.cos(t), r*np.sin(t), np.sin(lat)*np.ones_like(t),
                color=GRID_C, lw=0.5, alpha=GRID_A)
    # equador destacado
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), np.zeros_like(t),
            color="#7799BB", lw=1.0, alpha=0.7)


def plot_axes(ax):
    draw_arrow(ax, np.array([ 1, 0, 0]), 1.30, color="#0055AA", label="$S_1$")
    draw_arrow(ax, np.array([-1, 0, 0]), 1.20, color="#5588BB", label="")
    draw_arrow(ax, np.array([ 0, 1, 0]), 1.30, color="#AA2200", label="$S_2$")
    draw_arrow(ax, np.array([ 0,-1, 0]), 1.20, color="#CC4422", label="")
    draw_arrow(ax, np.array([ 0, 0, 1]), 1.35, color="#444444", label="$S_3$")
    draw_arrow(ax, np.array([ 0, 0,-1]), 1.25, color="#888888", label="")


def plot_base_great_circles(ax):
    xg,yg,zg = great_circle(np.array([0.,1.,0.]))
    ax.plot(xg,yg,zg, color=COLOR_Z, lw=0.9, ls="--", alpha=0.40)
    xg,yg,zg = great_circle(np.array([1.,0.,0.]))
    ax.plot(xg,yg,zg, color=COLOR_X, lw=0.9, ls="--", alpha=0.40)


def plot_arc_pairs(ax):
    states = {s["label"]: s["xyz"] for s in BB84}
    for l1,l2,c in [(r"$|H\rangle$",r"$|V\rangle$",COLOR_Z),
                    (r"$|+\rangle$",r"$|-\rangle$",COLOR_X)]:
        xs,ys,zs = arc_between(states[l1], states[l2])
        ax.plot(xs,ys,zs, color=c, lw=1.8, alpha=0.65)


def plot_states(ax):
    offsets = {
        r"$|H\rangle$": ( 0.14,  0.00,  0.18),
        r"$|V\rangle$": (-0.16,  0.00,  0.18),
        r"$|+\rangle$": ( 0.00,  0.16,  0.18),
        r"$|-\rangle$": ( 0.00, -0.22,  0.18),
    }
    for s in BB84:
        x,y,z = s["xyz"]
        c, mk, lbl = s["color"], s["marker"], s["label"]
        ax.scatter(x,y,z, s=580, c=c, alpha=GLOW_A, depthshade=False, zorder=4)
        ax.scatter(x,y,z, s=130, c=c, marker=mk, edgecolors="#333333",
                   linewidths=0.8, depthshade=False, zorder=5)
        ax.plot([x,x],[y,y],[z,0], color=c, lw=0.7, ls=":", alpha=0.55)
        ax.scatter(x,y,0, s=40, c=c, marker="+", alpha=0.6, depthshade=False)
        dx,dy,dz = offsets.get(lbl,(0.14,0.14,0.14))
        ax.text(x+dx,y+dy,z+dz, lbl, color=c, fontsize=12,
                ha="center", va="bottom", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.18", fc="#FFFFFF",
                          ec=c, alpha=0.85, lw=1.0))


def plot_legend(ax):
    handles = [
        mpatches.Patch(color=COLOR_Z, label="Base Z  (retilínea: H / V)"),
        mpatches.Patch(color=COLOR_X, label="Base X  (diagonal: ±45°)"),
        Line2D([0],[0], marker="o", color="k", markerfacecolor="#888888",
               markersize=7, label="Bit 0"),
        Line2D([0],[0], marker="^", color="k", markerfacecolor="#888888",
               markersize=7, label="Bit 1"),
    ]
    ax.legend(handles=handles, loc="lower left",
              facecolor="#F5F8FC", edgecolor="#AABBCC",
              labelcolor=TEXT_MAIN, fontsize=8.5, framealpha=0.92,
              title="Legenda", title_fontsize=9)


def configure_3d(ax):
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.3, 1.3)
    ax.set_zlim(-1.3, 1.3)
    ax.view_init(elev=22, azim=38)
    for pane in [ax.xaxis, ax.yaxis, ax.zaxis]:
        pane.set_pane_color((0,0,0,0))
        pane._axinfo["grid"]["color"] = (0,0,0,0)
    pole_kw = dict(color=TEXT_MUTED, fontsize=8, ha="center")
    ax.text( 0, 0,  1.50, "Circ. Esq. $|L\\rangle$", va="bottom", **pole_kw)
    ax.text( 0, 0, -1.45, "Circ. Dir. $|R\\rangle$", va="top",    **pole_kw)

# 4. Painel explicativo

def plot_info_panel(ax):
    ax.set_facecolor(BG)
    ax.set_axis_off()

    ax.text(0.5, 0.988, "Protocolo BB84", transform=ax.transAxes,
            ha="center", va="top", color=TEXT_MAIN, fontsize=12, fontweight="bold")
    ax.text(0.5, 0.948,
            "Bennett & Brassard (1984)\nDistribuição Quântica de Chaves (QKD)",
            transform=ax.transAxes, ha="center", va="top",
            color=TEXT_SEC, fontsize=8.5, linespacing=1.6)

    ax.axhline(0.912, color="#BBCCDD", lw=0.8, xmin=0.02, xmax=0.98)

    # Tabela
    headers = ["Estado", "Polar.", "Base", "Bit", "(S₁, S₂, S₃)"]
    rows = [
        (r"$|H\rangle$", "0°",   "Z", "0", "(+1,  0,  0)"),
        (r"$|V\rangle$", "90°",  "Z", "1", "(−1,  0,  0)"),
        (r"$|+\rangle$", "45°",  "X", "0", "( 0, +1,  0)"),
        (r"$|-\rangle$", "135°", "X", "1", "( 0, −1,  0)"),
    ]
    row_colors = [COLOR_Z, COLOR_Z, COLOR_X, COLOR_X]
    col_xs = [0.03, 0.21, 0.42, 0.57, 0.67]
    y_head = 0.878

    for hdr, cx in zip(headers, col_xs):
        ax.text(cx, y_head, hdr, transform=ax.transAxes,
                color="#336699", fontsize=8, fontweight="bold", va="top")

    ax.axhline(0.855, color="#BBCCDD", lw=0.6, xmin=0.02, xmax=0.98)

    for i, (row, rc) in enumerate(zip(rows, row_colors)):
        y = 0.823 - i*0.058
        ax.axhspan(y-0.022, y+0.036, xmin=0.01, xmax=0.99,
                   color=rc, alpha=0.08 if i%2==0 else 0.03)
        for j, (cell, cx) in enumerate(zip(row, col_xs)):
            ax.text(cx, y, cell, transform=ax.transAxes,
                    color=rc if j==0 else TEXT_MAIN,
                    fontsize=9 if j==0 else 8, va="top",
                    fontweight="bold" if j==0 else "normal")

    ax.axhline(0.598, color="#BBCCDD", lw=0.6, xmin=0.02, xmax=0.98)

    protocolo = (
        "Como funciona o BB84:\n\n"
        "1. Alice prepara fótons em um dos\n"
        "   quatro estados, escolhendo base\n"
        "   e bit aleatoriamente.\n\n"
        "2. Bob mede cada fóton em uma base\n"
        "   aleatória (Z ou X).\n\n"
        "3. Alice e Bob comparam publicamente\n"
        "   as bases (não os bits).\n\n"
        "4. Descartam medições com bases\n"
        "   divergentes → chave secreta.\n\n"
        "5. Interceptação por Eve causa erros\n"
        "   detectáveis (QBER ≥ 25 %)."
    )
    ax.text(0.04, 0.585, protocolo, transform=ax.transAxes,
            color=TEXT_SEC, fontsize=8.2, va="top", linespacing=1.55,
            fontfamily="monospace")

    ax.axhline(0.168, color="#BBCCDD", lw=0.6, xmin=0.02, xmax=0.98)

    stokes = (
        "Parâmetros de Stokes (S₁, S₂, S₃)\n"
        "Os quatro estados do BB84 residem no\n"
        "equador (S₃ = 0) da esfera, separados\n"
        "por 90° entre si — ângulo de polariz. θ\n"
        "corresponde a 2θ na esfera de Poincaré."
    )
    ax.text(0.04, 0.158, stokes, transform=ax.transAxes,
            color=TEXT_MUTED, fontsize=7.8, va="top", linespacing=1.5,
            style="italic")

    ax.text(0.5, 0.008,
            "Bennett & Brassard, Proc. IEEE Int. Conf. on Computers (1984)",
            transform=ax.transAxes, ha="center", va="bottom",
            color="#AABBCC", fontsize=6.5, style="italic")


# ─────────────────────────────────────────────────────────────────────────────
# 5. Main
# ─────────────────────────────────────────────────────────────────────────────

def main():
    plt.rcParams.update({"figure.dpi": 130, "text.usetex": False,
                         "font.family": "DejaVu Sans"})

    fig, ax3d, ax_tb = build_figure()

    plot_sphere(ax3d)
    plot_grid(ax3d)
    plot_axes(ax3d)
    plot_base_great_circles(ax3d)
    plot_arc_pairs(ax3d)
    plot_states(ax3d)
    plot_legend(ax3d)
    configure_3d(ax3d)
    plot_info_panel(ax_tb)

    plt.savefig("poincare_bb84.png", dpi=150, bbox_inches="tight",
                facecolor=BG)
    print("Figura salva em: poincare_bb84.png")
    plt.show()


if __name__ == "__main__":
    main()