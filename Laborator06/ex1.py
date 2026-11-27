#sinc trb esantionat ff fin
import numpy as np
import matplotlib.pyplot as plt

def exercitiul1(B, nume):
    t = np.linspace(-3, 3, 2000)
    x = np.sinc(B * t) ** 2

    fig, axs = plt.subplots(2, 2, figsize=(10, 7))
    fig.suptitle('Ex. 1 - sinc^2(B t), B = %s' % B)
    for ax, fs in zip(axs.flat, [1, 1.5, 2, 4]):
        Ts = 1 / fs
        n = np.arange(-int(3 * fs), int(3 * fs) + 1)   # t = 0 este mereu esantionat
        tn = n * Ts
        xn = np.sinc(B * tn) ** 2
        # reconstructia: x_hat(t) = sum_n x[n] * sinc((t - n*Ts) / Ts)
        x_hat = np.sinc((t[:, None] - tn[None, :]) / Ts) @ xn
        ax.plot(t, x, label='original')
        ax.stem(tn, xn, linefmt='C1-', markerfmt='C1o', basefmt=' ')
        ax.plot(t, x_hat, 'g--', label='reconstructie')
        ax.set_title('fs = %s Hz' % fs)
        ax.set_ylim(-0.3, 1.2)
    axs[0, 0].legend(fontsize=7)
    plt.tight_layout()
    plt.savefig(nume)
    plt.show()


exercitiul1(1, 'ex1_B1.pdf')
exercitiul1(0.5, 'ex1_B05.pdf')
# Observatie: spectrul lui sinc^2(B t) este nenul doar pentru |f| <= B, deci trebuie fs > 2B
# Pentru B = 1, fs = 1 si 1.5 sunt sub 2 (aliasing)
# fs = 2 e chiar la limita, iar fs = 4 reconstruieste bine. Cu B = 0.5 conditia e fs > 1, deci toate cazurile reconstruiesc bine.