import numpy as np
import matplotlib.pyplot as plt

def conv_iterata(x, nume, titlu):
    fig, axs = plt.subplots(4, figsize=(8, 9))
    fig.suptitle(titlu)
    axs[0].plot(x / np.max(np.abs(x)))
    axs[0].set_ylabel('x')
    for i in range(1, 4):
        x = np.convolve(x, x)                     # x <- x * x
        axs[i].plot(x / np.max(np.abs(x)))        # normalizat, ca sa se compare formele
        axs[i].set_ylabel('iteratia %d' % i)
    plt.tight_layout()
    plt.savefig(nume)
    plt.show()

conv_iterata(np.random.rand(100), 'ex2_aleator.pdf', 'Ex. 2 - convolutie iterata, vector aleator')

bloc = np.zeros(100)
bloc[40:60] = 1
conv_iterata(bloc, 'ex2_bloc.pdf', 'Ex. 2 - convolutie iterata, bloc dreptunghiular')
# Observatie: la fiecare convolutie semnalul se lungeste si devine mai
# neted, tinzand spre o forma de clopot (Gaussiana). Blocul devine mai intai triunghi, apoi curbe
# tot mai rotunjite. Convolutia a doua functii pozitive le "imprastie" si le netezeste.