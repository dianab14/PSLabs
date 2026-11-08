#ex3
import numpy as np
import matplotlib.pyplot as plt

f0 = 240
fs = 2300
f1 = 540
f2 = 840
 
t = np.linspace(0, 0.03, 1000, endpoint=False)      
n = np.arange(0, 0.03, 1 / fs) #momente de esantionare
x = np.sin(2 * np.pi * f0 * n)
 
fig, axs = plt.subplots(3, figsize=(8, 7), sharex=True)
fig.suptitle('Ex. 2 - aliasing')

axs[0].plot(t, np.sin(2 * np.pi * f0 * t), color='blue')
axs[0].plot(n, x, 'ko')
axs[0].set_ylabel('%d Hz' % f0)

axs[1].plot(t, np.sin(2 * np.pi * f1 * t), color='red')
axs[1].plot(n, x, 'ko')
axs[1].set_ylabel('%d Hz' % f1)

axs[2].plot(t, np.sin(2 * np.pi * f2 * t), color='green')
axs[2].plot(n, x, 'ko')
axs[2].set_ylabel('%d Hz' % f2)

axs[2].set_xlabel('t [s]')

for ax in axs:
    ax.set_xlim([0, 0.03])
    ax.set_ylim([-1, 1])

plt.tight_layout()
plt.savefig('ex2.pdf')
plt.show()
 
# verificare numerica: cele trei sinusoide dau aceleasi esantioane
print('aceleasi esantioane:',np.allclose(np.sin(2 * np.pi * f1 * n), x), np.allclose(np.sin(2 * np.pi * f2 * n), x))

#ex4
#fs>2f, frecventa maxima e 200 deci fs minima ar trebui sa fie 2*200=400Hz