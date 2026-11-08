import sounddevice as sd
import scipy.io.wavfile as wf

fs = 90000
durata = 4

print('Incepe inregistrarea')
semnal = sd.rec(int(durata * fs), samplerate=fs, channels=1)
sd.wait()
print('Gata')

wf.write('vocale.wav', fs, semnal) 