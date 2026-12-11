from mpi4py import MPI
import numpy as np, sys, time
sys.path.insert(0, "../serial")
from mc_area import hits_for_chunk

comm = MPI.COMM_WORLD; rank, size = comm.Get_rank(), comm.Get_size()
n = int(float(sys.argv[1]))
mask = np.load("shape.npy")
seed = np.random.SeedSequence(42).spawn(size)[rank]
my_n = n // size + (1 if rank < n % size else 0)

comm.Barrier(); t = time.time()
my_hits = hits_for_chunk(mask, my_n, seed)
total = comm.reduce(my_hits, op=MPI.SUM, root=0)
comm.Barrier(); dt = time.time() - t

if rank == 0:
    area = total / n * mask.size; exact = int(mask.sum())
    print(f"N={n} ranks={size} hits={total} area={area:.0f} exact={exact} err={abs(area-exact)/exact:.4%} time={dt:.2f}s")
