import numpy as np
import matplotlib.pyplot as plt

def fereastra_dreptunghiulara(Nw):
    return np.ones(Nw)


def fereastra_hanning(Nw):
    n = np.arange(Nw)
    return 0.5 * (1 - np.cos(2 * np.pi * n / Nw))

Nw = 200
fs = 1000
f = 100
t = np.linspace(0, Nw / fs, Nw, endpoint=False)
sinus = 1 * np.sin(2 * np.pi * f * t)       # A = 1, faza 0

w_drept = fereastra_dreptunghiulara(Nw)
w_hann = fereastra_hanning(Nw)

fig, axs = plt.subplots(3, figsize=(8, 8), sharex=True)
fig.suptitle('Ex. 5 - sinus de 100 Hz trecut prin ferestre (Nw = 200)')
axs[0].plot(t, sinus)
axs[0].set_ylabel('sinus')
axs[1].plot(t, sinus * w_drept)
axs[1].plot(t, w_drept, 'r--', linewidth=0.8)
axs[1].set_ylabel('dreptunghiulara')
axs[2].plot(t, sinus * w_hann)
axs[2].plot(t, w_hann, 'r--', linewidth=0.8)
axs[2].set_ylabel('Hanning')
axs[2].set_xlabel('t [s]')
plt.savefig('ex5.pdf')
plt.show()