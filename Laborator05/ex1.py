import numpy as np
import matplotlib.pyplot as plt
import datetime

x = np.genfromtxt('Train.csv', delimiter=',', skip_header=1, usecols=-1)
N = len(x)        

#a)
Ts = 3600 # o ora in secunde
fs = 1 / Ts
print('a) fs = 1 esantion / ora = 1/3600 Hz =', fs, 'Hz')

#b)
ore = N  # un esantion pe ora
zile = ore / 24
print('b) %d ore = %.1f zile = %.2f ani' % (ore, zile, zile / 365))

#c)
f_max = fs / 2 #fs > 2xf_max
print('c) f_max = fs/2 = %.3e Hz' % f_max)

#d)
X = np.fft.fft(x)
X = abs(X / N)                           # normalizare
X = X[:N // 2]                           # jumatatea utila (frecvente pozitive)
f = fs * np.arange(N // 2) / N           # axa frecventelor in Hz
 
plt.figure(figsize=(8, 4))
plt.semilogy(f, X)
plt.title('d) Modulul transformatei Fourier')
plt.xlabel('Frecventa [Hz]')
plt.ylabel('|X(f)|')
plt.grid(True, which='both')
plt.savefig('ex1_d.pdf')
plt.show()

#e)
print('e) media semnalului =', np.mean(x), '| |X[0]| =', X[0])
# media e diferita de 0 si corespunde frecventei de 0 hz in transformata fourier
#ca sa scapam de ea scadem din fiecare esantion media 
x_original = x.copy()                    # copie a semnalului cu valorile reale
x = x - np.mean(x)                       # eliminam componenta continua                       # eliminam componenta continua
X = abs(np.fft.fft(x) / N)[:N // 2]      # recalculam modulul, acum fara componenta continua

#f)
indici = np.argsort(X)[::-1][:4]
print('f) primele 4 valori ale modulului:')
for i in indici:
    print(' |X| = %.2f | f = %.3e Hz' % (X[i], f[i] ))
    
#g)
date_text = np.genfromtxt('Train.csv', delimiter=',', skip_header=1, usecols=1, dtype=str)
data_start = datetime.datetime.strptime(date_text[0], '%d-%m-%Y %H:%M')

start = 1001
while (data_start + datetime.timedelta(hours=start)).weekday() != 0 or (start % 24) != (data_start.hour % 24):
    start = start + 1
print('g) esantion de start (luni):', start)

luna = 30 * 24
plt.figure(figsize=(8, 4))
plt.plot(np.arange(start, start + luna), x_original[start:start + luna])
plt.title('g) o luna de trafic, incepand intr-o zi de luni')
plt.xlabel('Esantioane (ore)')
plt.ylabel('Numar de masini')
plt.savefig('ex1_g.pdf')
plt.show()

#h)
#Putem sa cream un vector profil pe care sa-l initiem cu 168 valori de 0 (24x7 = 168 de ore intr-o saptamana).
#Apoi cream profilul fiecarei ore dintr-o saptamana facand media dintre toate esantioanele de la aceasi ora din fiecare saptamana.
#Cu un vector de sume (initializat tot cu 168 valori de 0) calculam pentru fiecare ora de inceput suma traficului pt urmatoarele 48 de ore.
#De ce 48h? teoretic in weekend traficul ar trebui sa fie mai scazut, de aceea cautam sa identificam cele mai mici 48 de valori consecutive (sa presupunem ca acelea ar marca zilele de sambata si duminica).
#O data gasit intervalul cel mai mic(cea mai mica valoare din vectorul de sume = start_weekend), urmatoarea valoare ar trebui sa fie pt ziua de luni (luni = (start_weekend + 48) % 168 )
#Astfel putem alege un esantion de start mai mare decat 1000 care sa fie la inceputul unei zile de luni, pentru a desena o luna de trafic.
#Limitari: metoda gaseste ziua saptamanii, dar nu data exacta, iar ora este aproximativa, deoarece nimic nu ne garanteaza ca acele 48 de valori minime consecutive reprezinta 2 zile fixe de weekend. 
#Acuratetea depinde de cat de lung este semnalul (cu mai multe saptamani media este mai stabila si zgomotul se atenueaza),
#de zgomot, de cat de regulat este traficul si de sarbatori sau evenimente care strica tiparul saptamanal.

#i)
X_complet = np.fft.fft(x)
frecvente = np.fft.fftfreq(N, d=Ts)      # frecventele pentru toate cele N valori, cu semn
f_sapt = 5 / (7 * 86400)                       # 5 cicluri / saptamana, in Hz
masca_sapt = np.abs(frecvente) <= f_sapt       # pastram frecventele sub prag (si pozitive, si negative)
x_sapt = np.fft.ifft(X_complet * masca_sapt).real # facem filtrarea, cu transformata inversa sa revenim de la frecventa la timp

plt.figure(figsize=(8, 4))
plt.plot(x[9000:10000], alpha=0.4, label='original')
plt.plot(x_sapt[9000:10000], linewidth=2, label='componenta saptamanala')
plt.xlabel('Esantioane (ore)')
plt.ylabel('Numar de masini')
plt.title('i) filtrare saptamanala')
plt.legend()
plt.savefig('ex1_i.pdf')
plt.show()
