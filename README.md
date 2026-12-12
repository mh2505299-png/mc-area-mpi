# MC-Area: Distributed Monte Carlo Area Estimation with MPI

Estimating the area of an irregular shape in an image by random sampling, split across MPI ranks and combined with `Reduce`.



## Team
| Name | Student ID | GitHub |
|------|-----------|--------|
| Mahmoud Yossry | TODO | MahmoudYousry4 |
| Mostafa Mohamed Abdelnaby | TODO | Muztafa-del |
| Youssef Gomaa | TODO | youdevgomaa |
| Mohamed Hany | TODO | mh2505299-png |
| Mohamed Elshafei | TODO | mohamedalshafei88-design|

## Problem
Measuring irregular areas from images (lakes, farmland, regions in a scan) where no formula exists. We estimate the area of a black shape by throwing N random points: area ~= (hits / N) x (H x W).

## Our extension
1. Error vs N (N = 1e4 .. 1e8), log-log slope.
2. Speedup on 1..8 MPI ranks (S = T1/Tp).

## Results (measured on our cluster)
Exact black pixels: 425451 of 1500000.

| N | mean error (5 seeds) |
|---|---|
| 1e4 | 1.4854% |
| 1e5 | 0.4420% |
| 1e6 | 0.1688% |
| 1e7 | 0.0480% |
| 1e8 | 0.0139% |

Log-log slope: -0.502 (theory: -0.5).

Speedup at N = 1e8 (single run each, not averaged):

| ranks | time | S |
|---|---|---|
| 1 | 2.06s | 1.00 |
| 2 | 1.23s | 1.67 |
| 3 | 0.73s | 2.82 |
| 4 | 0.88s | 2.34 |
| 5 | 0.74s | 2.78 |
| 6 | 0.69s | 2.99 |
| 7 | 0.91s | 2.26 |
| 8 | 0.93s | 2.21 |

Speedup plateaus around 2.2x-3x. Docker CPU limit: none (cpu.max = max). Cause not proven.

Correctness: serial hits = MPI hits = 568000 (N = 2e6, 6 ranks) -> PASS.

## Run
    docker compose up -d --build
    python3 make_shape.py
    python3 mc_area.py 1e7
    mpirun --hostfile hostfile -n 6 python3 mc_area_mpi.py 1e8
    python3 test_correctness.py
