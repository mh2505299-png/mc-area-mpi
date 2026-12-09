import numpy as np
from mc_area import estimate
mask = np.load("shape.npy"); exact = int(mask.sum())
Ns, errs = [], []
for n in [10**4, 10**5, 10**6, 10**7, 10**8]:
    # نكرر بـ 5 seeds مختلفة وناخد متوسط الـ error عشان العشوائية
    e = [abs(estimate(mask, n, seed=s)[1] - exact) / exact for s in range(5)]
    Ns.append(n); errs.append(float(np.mean(e)))
    print(f"N={n:>10} mean_err={np.mean(e):.4%}")
slope = np.polyfit(np.log10(Ns), np.log10(errs), 1)[0]
print("log-log slope:", round(float(slope), 3), "(expected about -0.5)")
