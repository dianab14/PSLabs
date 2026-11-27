import numpy as np

N = 100
p = np.random.randint(-10, 11, N + 1)             
q = np.random.randint(-10, 11, N + 1)

# a) inmultire directa
r_direct = np.zeros(2 * N + 1, dtype=int)
for i in range(N + 1):
    for j in range(N + 1):
        r_direct[i + j] = r_direct[i + j] + p[i] * q[j]

# b) prin convolutie cu FFT
L = len(p) + len(q) - 1                           # lungimea rezultatului
r_fft = np.fft.ifft(np.fft.fft(p, L) * np.fft.fft(q, L)).real
r_fft = np.round(r_fft).astype(int)               # coeficientii sunt intregi

print('cele doua metode dau acelasi polinom:', np.array_equal(r_direct, r_fft))