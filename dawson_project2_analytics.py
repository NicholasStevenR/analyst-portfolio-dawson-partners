import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
SEED=5035; OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng=np.random.default_rng(SEED); x=np.arange(24); ticks=x[::4]; tlabels=[f"M{i+1}" for i in range(0,24,4)]
# Run this script to regenerate chart_p2.png -- see main repo for full implementation
print(f"Seed: {SEED}, Output: {OUT}")
