"""
Один простой читаемый график процесса метода золотого сечения:
сверху — функция, снизу — каскад отрезков [a_k, b_k] по итерациям,
с отброшенной (красной) и оставшейся (зелёной) частями.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from core.one_dimentional_optimization import OneDimensionalOptimization


def plot_search_process(opt: OneDimensionalOptimization,
                        x_min: float, f_min: float,
                        max_iter_to_show: int | None = None,
                        save_path: str | Path = "plot_search_process.png") -> None:
    """
    Один график:
      - верхняя панель: функция f(x) на [a,b] + точка минимума;
      - нижняя панель: для каждой итерации полоса [a_k, b_k],
        красным — отброшенная часть, зелёным — оставшаяся,
        вертикальные штрихи — x1, x2 этой итерации.
    """
    plt.rcParams.update({
        "font.size": 14,
        "axes.titlesize": 16,
        "axes.labelsize": 15,
        "legend.fontsize": 12,
        "xtick.labelsize": 13,
        "ytick.labelsize": 13,
        "lines.linewidth": 2.5,
    })

    a0, b0 = opt.left_border, opt.right_border
    hist = opt.list_of_points_x
    if max_iter_to_show is not None:
        hist = hist[:max_iter_to_show]

    fig, (ax_f, ax_it) = plt.subplots(
        2, 1, figsize=(12, 9),
        gridspec_kw={"height_ratios": [1.1, 1.4], "hspace": 0.35}
    )

    # top
    xs = np.linspace(a0, b0, 1000)
    ys = [opt.func_f(x) for x in xs]
    ax_f.plot(xs, ys, color="royalblue", linewidth=3,
              label="f(x) = 1.35·cos(0.54x) + 0.78x² − 2.06")
    ax_f.plot(x_min, f_min, marker="*", color="red", markersize=20,
              zorder=5, label=f"x_min ≈ {x_min:.6f}")
    ax_f.axvline(0, color="gray", linestyle="--", linewidth=1.5)
    ax_f.set_xlim(a0, b0)
    ax_f.set_xlabel("x")
    ax_f.set_ylabel("f(x)")
    ax_f.set_title("Функция и точка минимума на [−5; 5]")
    ax_f.grid(True, linestyle=":", alpha=0.7)
    ax_f.legend(loc="upper center")

    # down
    n = len(hist)
    y_positions = list(range(n))[::-1]  # сверху первая итерация

    for y, it in zip(y_positions, hist):
        # оставшийся отрезок [a, b] — зелёный
        ax_it.plot([it.a, it.b], [y, y], color="green", linewidth=12,
                   solid_capstyle="butt", alpha=0.85)
        # отброшенная часть: до x1 или после x2
        if it.f1 <= it.f2:
            # оставили [a, x2], отбросили (x2, b]
            ax_it.plot([it.x2, it.b], [y, y], color="red", linewidth=12,
                       solid_capstyle="butt", alpha=0.75)
        else:
            # оставили [x1, b], отбросили [a, x1)
            ax_it.plot([it.a, it.x1], [y, y], color="red", linewidth=12,
                       solid_capstyle="butt", alpha=0.75)
        # внутренние точки x1, x2
        ax_it.plot([it.x1, it.x1], [y - 0.35, y + 0.35],
                   color="black", linewidth=2)
        ax_it.plot([it.x2, it.x2], [y - 0.35, y + 0.35],
                   color="black", linewidth=2, linestyle="--")

    ax_it.set_yticks(y_positions)
    ax_it.set_yticklabels([f"k={it.k}" for it in hist])
    ax_it.set_xlim(a0, b0)
    ax_it.set_ylim(-0.8, n - 0.2)
    ax_it.set_xlabel("x")
    ax_it.set_title("Процесс сужения отрезка: зелёный — оставлен, красный — отброшен\n"
                    "сплошная вертикаль = x₁, штриховая = x₂")
    ax_it.grid(True, axis="x", linestyle=":", alpha=0.7)

    # легенда для нижней панели (вне осей, чтобы не мешала)
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    handles = [
        Patch(color="green", label="оставшийся отрезок [a,b]"),
        Patch(color="red", label="отброшенная часть"),
        Line2D([0], [0], color="black", lw=2, label="x₁ (сплошная)"),
        Line2D([0], [0], color="black", lw=2, ls="--", label="x₂ (штриховая)"),
        Line2D([0], [0], marker="*", color="red", lw=0, markersize=15,
               label="x_min"),
    ]
    ax_it.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.18),
                 ncol=3, frameon=False)

    fig.savefig(save_path, dpi=200, bbox_inches="tight")
    plt.show()
