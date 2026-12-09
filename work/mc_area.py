import numpy as np, time, sys

def hits_for_chunk(mask, n, seed_seq, batch=1_000_000):
    rng = np.random.default_rng(seed_seq)
    H, W = mask.shape
    hits, left = 0, n
    while left > 0:
        b = min(batch, left)
        ys = rng.integers(0, H, b); xs = rng.integers(0, W, b)
        hits += int(mask[ys, xs].sum()); left -= b
    return hits

def estimate(mask, n, nchunks=1, seed=42):
    seeds = np.random.SeedSequence(seed).spawn(nchunks)
    counts = [n // nchunks + (1 if i < n % nchunks else 0) for i in range(nchunks)]
    hits = sum(hits_for_chunk(mask, c, s) for c, s in zip(counts, seeds))
    return hits, hits / n * mask.size

if __name__ == "__main__":
    n = int(float(sys.argv[1])); mask = np.load("shape.npy")
    t = time.time(); hits, area = estimate(mask, n); dt = time.time() - t
    exact = int(mask.sum())
    print(f"N={n} hits={hits} area={area:.0f} exact={exact} err={abs(area-exact)/exact:.4%} time={dt:.2f}s")
