import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sig

trafic = np.genfromtxt('Train.csv', delimiter=',', skip_header=1, usecols=-1)
Ts = 3600
fs = 1 / Ts                                       # 1 esantion pe ora, in Hz
nyquist = fs / 2

# (a) trei zile = 72 de ore
start = 0
x = trafic[start:start + 72]
ore = np.arange(72)

# (b) medie alunecatoare
plt.figure(figsize=(8, 4))
plt.plot(ore, x, 'k', alpha=0.4, label='original')
for w in [5, 9, 13, 17]:
    y = np.convolve(x, np.ones(w), 'valid') / w
    plt.plot(ore[(w - 1) // 2:(w - 1) // 2 + len(y)], y, label='w = %d' % w)
plt.xlabel('Ora')
plt.ylabel('Numar de masini')
plt.title('Ex. 6b - medie alunecatoare')
plt.legend(fontsize=8)
plt.savefig('ex6_b.pdf')
plt.show()
# Cu cat w e mai mare, cu atat semnalul e mai neted (se pierd varfurile si detaliile), iar rezultatul are w-1 esantioane mai putin

# (c) frecventa de taiere
f_taiere = 3 / 86400
Wn = f_taiere / nyquist
spectru = np.abs(np.fft.fft(x - np.mean(x)))[:len(x) // 2] # scoatem componenta continua, facem fft, pastram modulul si doar jumatate din frecvente
frecv = np.fft.fftfreq(len(x), d=Ts)[:len(x) // 2] # axa frecventeleor in hz

plt.figure(figsize=(8, 4))
plt.plot(frecv, spectru)
plt.axvline(f_taiere, color='r', linestyle='--', label='frecventa de taiere')
plt.xlabel('Frecventa [Hz]')
plt.ylabel('|X(f)|')
plt.title('Ex. 6c - spectrul celor 3 zile')
plt.legend()
plt.savefig('ex6_c.pdf')
plt.show()

# (d) filtre Butterworth si Chebyshev de ordin 5
ordin = 5
b_but, a_but = sig.butter(ordin, Wn, btype='low')
b_cheb, a_cheb = sig.cheby1(ordin, 5, Wn, btype='low')       # rp = 5 dB

w_but, h_but = sig.freqz(b_but, a_but)
w_cheb, h_cheb = sig.freqz(b_cheb, a_cheb)

plt.figure(figsize=(8, 4))
plt.plot(w_but / np.pi, 20 * np.log10(abs(h_but)), label='Butterworth')
plt.plot(w_cheb / np.pi, 20 * np.log10(abs(h_cheb)), label='Chebyshev (rp = 5 dB)')
plt.axvline(Wn, color='r', linestyle='--', label='Wn')
plt.ylim(-60, 5)
plt.xlabel('Frecventa normalizata (1 = Nyquist)')
plt.ylabel('Amplitudine [dB]')
plt.title('Ex. 6d - Butterworth & Chebyshev')
plt.legend()
plt.savefig('ex6_d.pdf')
plt.show()

# (e) filtrarea datelor
x_but = sig.filtfilt(b_but, a_but, x)
x_cheb = sig.filtfilt(b_cheb, a_cheb, x)

plt.figure(figsize=(8, 4))
plt.plot(ore, x, 'k', alpha=0.4, label='date brute')
plt.plot(ore, x_but, label='Butterworth')
plt.plot(ore, x_cheb, label='Chebyshev (rp = 5 dB)')
plt.xlabel('Ora')
plt.ylabel('Numar de masini')
plt.title('Ex. 6e - semnalul filtrat')
plt.legend()
plt.savefig('ex6_e.pdf')
plt.show()


