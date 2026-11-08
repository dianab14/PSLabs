import numpy as np
import matplotlib.pyplot as plt
import os 
import scipy.io.wavfile as wf

FISIER = 'vocale.wav'
 
if os.path.exists(FISIER):
    fs, semnal = wf.read(FISIER)                   # a) citire din fisier
    semnal = semnal.astype(float)
 
N = len(semnal)
lungime = int(0.01 * N)                            # b) grupuri de 1% din semnal
pas = lungime // 2                                 #    suprapunere de 50%
coloane = []
for start in range(0, N - lungime + 1, pas):
    grup = semnal[start:start + lungime]
    X = np.fft.fft(grup)                            # c) FFT pe fiecare grup
    coloane.append(np.abs(X[:lungime // 2]))        # d) valoarea absoluta, doar jumatatea utila
S = np.array(coloane).T
 
# e) afisare figura
plt.figure(figsize=(8, 4))
plt.imshow(S, origin='lower', aspect='auto', extent=[0, N / fs, 0, fs / 2], cmap='viridis')
plt.ylim(0, min(5000, fs / 2))
plt.xlabel('Timp (s)')
plt.ylabel('Frecventa (Hz)')
plt.title('Ex. 6 - spectrograma')
plt.colorbar(label='|FFT|')
plt.savefig('ex6.pdf')
plt.show()