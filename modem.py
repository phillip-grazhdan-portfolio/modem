import numpy as np
import scipy.io.wavfile as wav

def tone_power(samples, N, f, fs):
    i = 0
    q = 0
    for n in range(0, N):
        angle = 2 * np.pi * f * n / fs
        i += samples[n] * np.cos(angle)
        q += samples[n] * np.sin(angle)

    return i**2+q**2



if __name__ == '__main__':
    fs, samples = wav.read('message.wav')
    print(tone_power(samples, 48000, 160, fs))
