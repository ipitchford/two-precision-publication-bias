"""Draw the analytic example in the paper. The figure is illustrative."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.special import erf

def normal(x, variance):
    return np.exp(-x*x/(2*variance)) / math.sqrt(2*math.pi*variance)

def skew(x):
    return erf(x / math.sqrt(2))

palette = ["#874970", "#B9792F", "#006E6B"]
fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.75), layout="constrained")
x = np.linspace(-7, 7, 721)
h = skew(math.sqrt(3/10) * x)
for delta, colour, label in zip([-0.5, 0, 0.5], palette,
                                ["Negative mean", "Zero mean", "Positive mean"]):
    axes[0].plot(x, normal(x, 4)*(1+delta*skew(math.sqrt(3)/2*x)),
                 color=colour, label=label, lw=1.85)
    axes[1].plot(x, (1+0.75*h)/(4*(1+delta*h)), color=colour, lw=1.85)
for sigma, style in [(1, "-"), (2, "--")]:
    axes[2].plot(x, normal(x, 1+4/sigma**2)*(1+0.75*h),
                 ls=style, color="#343C50", lw=1.85, label=f"SE = {sigma}")
for i, (ax, title, xlabel, ylabel) in enumerate(zip(axes,
        ["True effects", "Publication probability", "Published results"],
        ["True effect", "Signed z-score", "Signed z-score"],
        ["Density", "Probability", "Conditional density"])):
    ax.set_title(title, fontsize=10.3, loc="left", weight="bold")
    ax.set_xlabel(xlabel, fontsize=8.5); ax.set_ylabel(ylabel, fontsize=8.5)
    ax.spines[["right","top"]].set_visible(False)
    ax.set_xlim(-7, 7); ax.set_xticks([-6,-3,0,3,6])
    ax.tick_params(labelsize=8); ax.grid(axis="y", alpha=.14)
    if i == 1: ax.set_ylim(0,1)
    else: ax.set_ylim(bottom=0)
axes[0].legend(frameon=False, fontsize=6.8, loc="upper left", bbox_to_anchor=(0,-.24), ncol=2)
axes[2].legend(frameon=False, fontsize=7, loc="upper right")
fig.savefig(Path(__file__).with_name("witness.pdf"), bbox_inches="tight")
