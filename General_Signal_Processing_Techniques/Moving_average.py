import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq

# Example input signal with 5000 random samples
np.random.seed(0)  # Seed for reproducibility
X = np.random.rand(5000)

# Create an array to hold the output signal
Y = np.zeros(5000)

# Implementing the moving average filter
for i in range(50, 4950):
    Y[i] = np.mean(X[i - 50:i + 51])

# Define the moving average filter kernel
filter_length = 101
kernel = np.ones(filter_length) / filter_length

# FFT of the filter kernel
kernel_f = fft(kernel, 5000)  # Perform FFT with the length of the input signal
xf = fftfreq(5000, 1.0 / 800.0)[:2500]  # Only take the positive frequencies

# Frequency response of the signals
N = len(X)
T = 1.0 / 800.0  # Sample spacing, assuming 800 Hz sampling rate

# FFT of input and output signals
X_f = fft(X)
Y_f = fft(Y)

# Compute phase
phase_kernel = np.angle(kernel_f)
phase_input = np.angle(X_f)
phase_output = np.angle(Y_f)
phase_difference = phase_output - phase_input

# Plotting the input and output signals
plt.figure(figsize=(10, 8))

plt.subplot(4, 1, 1)
plt.plot(X, label='Input Signal')
plt.plot(Y, label='Filtered Signal')
plt.xlabel('Sample Index')
plt.ylabel('Amplitude')
plt.title('Input and Filtered Signals')
plt.legend()

# Plotting the frequency response
plt.subplot(4, 1, 2)
plt.semilogy(xf, 2.0 / N * np.abs(X_f[:2500]), label='Input Signal')
plt.semilogy(xf, 2.0 / N * np.abs(Y_f[:2500]), label='Filtered Signal')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Amplitude')
plt.title('Frequency Response of Signals')
plt.legend()

# Plotting the frequency response of the filter itself
plt.subplot(4, 1, 3)
plt.semilogy(xf, 2.0 / 5000 * np.abs(kernel_f[:2500]), label='Moving Average Filter')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Amplitude')
plt.title('Frequency Response of Moving Average Filter')
plt.legend()
plt.grid()

# Plotting the phase response and phase difference
plt.subplot(4, 1, 4)
# plt.plot(xf, phase_input[:2500], label='Input Signal Phase')
# plt.plot(xf, phase_output[:2500], label='Output Signal Phase')
# plt.plot(xf, phase_kernel[:2500], label='Filter Phase')
plt.plot(xf, phase_difference[:2500], label='Phase Difference', linestyle='dashed')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Phase (radians)')
plt.title('Phase Response and Phase Difference')
plt.legend()

plt.tight_layout()
plt.show()
