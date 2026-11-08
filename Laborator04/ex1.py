import time
import numpy as np
import matplotlib.pyplot as plt
import math

def dft_matrice(x):
    N = len(x)
    F = np.zeros((N, N), dtype=complex)
    for k in range(N):
        for n in range(N):
            F[k, n] = math.e ** (-2j * math.pi * k * n / N)
    return F @ x
 
 
def fft_propriu(x):
    N = len(x)
    if N == 1:
        return x.astype(complex)
    pare = fft_propriu(x[0::2]) #esantioane pare
    impare = fft_propriu(x[1::2]) #esantioane impare
    factor = np.exp(-2j * np.pi * np.arange(N // 2) / N)
    return np.concatenate((pare + factor * impare, pare - factor * impare))
 
 
def masoara(functie, x, repetari):
    t_min = None
    for _ in range(repetari):
        start = time.perf_counter()
        functie(x)
        dt = time.perf_counter() - start
        if t_min is None or dt < t_min:
            t_min = dt
    return t_min
 
 
dimensiuni = [128, 256, 512, 1024, 2048, 4096, 8192]
t_dft = []
t_fft = []
t_np = []
for N in dimensiuni:
    x = np.random.rand(N) #generam esantioane
    t_dft.append(masoara(dft_matrice, x, 1))
    t_fft.append(masoara(fft_propriu, x, 3))
    t_np.append(masoara(np.fft.fft, x, 20))
    print('N =', N, '| DFT: %.5f s | FFT propriu: %.5f s | numpy.fft: %.6f s' % (t_dft[-1], t_fft[-1], t_np[-1]))
 
plt.figure()
plt.semilogy(dimensiuni, t_dft, 'o-', label='DFT')
plt.semilogy(dimensiuni, t_fft, 'o-', label='FFT propriu')
plt.semilogy(dimensiuni, t_np, 'o-', label='numpy.fft')
plt.xlabel('N')
plt.ylabel('Timp de executie [s]')
plt.title('Ex. 1 - timpi de executie (scara logaritmica)')
plt.legend()
plt.savefig('ex1.pdf')
plt.show()
