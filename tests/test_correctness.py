import subprocess, numpy as np
from mc_area import estimate
N, P = 2_000_000, 6
mask = np.load("shape.npy")
serial_hits, _ = estimate(mask, N, nchunks=P)
out = subprocess.run(["mpirun","--hostfile","hostfile","-n",str(P),"python3","mc_area_mpi.py",str(N)],capture_output=True,text=True).stdout
mpi_hits = int(out.split("hits=")[1].split()[0])
print("serial hits:", serial_hits, "| mpi hits:", mpi_hits)
print("PASS" if serial_hits == mpi_hits else "FAIL")
