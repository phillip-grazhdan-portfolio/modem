import sys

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
    fs, data = wav.read("message.wav")
    bit_length = 160
    fs = 48000
    bits = [data[i:i+bit_length] for i in range(0, len(data), bit_length)]

    bit_data = ''

    for bit in bits:
        if tone_power(bit, bit_length, 2025, fs) > tone_power(bit, bit_length, 2225, fs):
            bit_data += '0'
        else:
            bit_data += '1'

    text = ''

    for i in range(0, len(bits), 10):
        block = bit_data[i:i + 10]

        start_bit = block[0]
        data = block[1:9]
        stop_bit = block[9]

        data = data[::-1]
        ascii_data = int(data, 2)
        text += chr(ascii_data)

    print(text)