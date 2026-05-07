# modem
### Phillip Grazhdan

---

*Requires `numpy` and `scipy.io.wavfile`*

Convert a `.wav` tone into ASCII text using the Bell 103 modem protocol

For this, there are a set of procedures: 
- Grabbing the data and frequency of the tone
- Splitting the data into bits of 160 samples
- Each bit will be calculated for it's I/Q pair using the pseudocode found in the assignment
  - If a single-candidate frequency of 2025 Hz returns a larger power than 2225 Hz, 0 is added to the bit stream, otherwise 1 is added.
- After all of that, the entire bit stream is processed as such:
  - A block contains 10 bits, a starter bit, 8 bits of data, and an ending bit
  - Each data segment is reversed for LSB-first order
  - The data segment is converted into an ASCII integer by using Python's `int` function with base 2 decoding
  - Finally, the ASCII integer is converted into a `chr`, which is appended to the final text variable

Seems to work now. Great!

The hardest part was understanding what to do at first, but after enough reading through I could just piece everything together. Not too bad.
