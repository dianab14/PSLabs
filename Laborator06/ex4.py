import numpy as np

n = 20
k = np.arange(n)
x = np.exp(-k / 5) + 0.1 * np.random.rand(n)
d = 7
y = np.roll(x, d) # deplasare circulara cu d pozitii

X = np.fft.fft(x)
Y = np.fft.fft(y)
r_inm = np.fft.ifft(np.conj(X) * Y).real      # teorema de deplasare circulara
r_imp = np.fft.ifft(Y / X).real

print('d real =', d)
print('argmax IFFT(conj(FFT(x))*FFT(y))  =', np.argmax(r_inm))
print('argmax IFFT(FFT(y)/FFT(x))        =', np.argmax(r_imp))
