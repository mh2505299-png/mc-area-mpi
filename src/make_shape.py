import numpy as np
H, W = 1000, 1500
y, x = np.mgrid[0:H, 0:W]
mask = ((x-500)**2 + (y-500)**2 < 300**2) | ((abs(x-1000) < 250) & (abs(y-600) < 150 + 0.1*(x-1000)))
np.save("shape.npy", mask)
print("exact black pixels:", int(mask.sum()), "of", H*W)
