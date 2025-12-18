import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import CheckButtons
from typing import List


def fft(data: List[float], sampling_freq: int) -> List[float]:
    """
    :returns fft of a signal and frequency bins
    :single-sided fft
    :Normalizes for single-sided power calculation versus double-sided
    """

    N = len(data)
    T = 1 / sampling_freq
    yf = np.fft.fft(data)
    xf = np.fft.fftfreq(N, T)[:N // 2]
    yf = 2.0 / N * np.abs(yf[0:N // 2])
    return xf, yf


# Example data for demonstration (replace with your actual data)
raw_v1 = [np.random.randn(1000) for _ in range(5)]
red_v1, red_v3, red_v5 = raw_v1, raw_v1, raw_v1
ired_v1, ired_v3, ired_v5 = raw_v1, raw_v1, raw_v1
tv1, tv3, tv5 = np.linspace(0, 10, 1000), np.linspace(0, 10, 1000), np.linspace(0, 10, 1000)
v1, v3, v5 = ['Example Data 1'], ['Example Data 3'], ['Example Data 5']
fs = 100  # Example sampling frequency

for i in range(0, len(raw_v1)):
    if red_v5[i] is not None:
        fig, axes = plt.subplots(2, 2, figsize=(15, 6))
        print(f"Data: {v1[i]}")
        print(f"Data: {v3[i]}")
        print(f"Data: {v5[i]}")

        # Time-domain Red PPG signal
        line1, = axes[0, 0].plot(tv5, red_v5[i], label='Heavy', color='green')
        line2, = axes[0, 0].plot(tv1, red_v1[i], label='Normal', color='blue')
        line3 = axes[0, 0].plot(tv3, red_v3[i], label='Breathless', color='red')[0] if red_v3[i] is not None else None
        axes[0, 0].set_xlabel('Time [s]')
        axes[0, 0].set_ylabel('PPG')
        axes[0, 0].set_title(f'Red')
        axes[0, 0].set_xlim(0, 25)
        axes[0, 0].grid()

        # Time-domain Infrared PPG signal
        line4, = axes[0, 1].plot(tv1, ired_v1[i], label='Normal', color='blue')
        line5, = axes[0, 1].plot(tv3, ired_v3[i], label='Breathless', color='red')
        line6, = axes[0, 1].plot(tv5, ired_v5[i], label='Heavy', color='green')
        axes[0, 1].set_xlabel('Time [s]')
        axes[0, 1].set_ylabel('PPG')
        axes[0, 1].set_title(f'Infrared')
        axes[0, 1].set_xlim(0, 25)
        axes[0, 1].grid()

        # Frequency-domain Red PPG signal
        xf, yf = fft(red_v1[i], fs)
        line7, = axes[1, 0].semilogy(xf, yf, label='Normal', color='blue')
        xf, yf = fft(red_v3[i], fs)
        line8, = axes[1, 0].semilogy(xf, yf, label='Breathless', color='red')
        xf, yf = fft(red_v5[i], fs)
        line9, = axes[1, 0].semilogy(xf, yf, label='Heavy', color='green')
        axes[1, 0].set_xlabel('Frequency [Hz]')
        axes[1, 0].set_ylabel('PPG FFT')
        axes[1, 0].set_title(f'Red')
        axes[1, 0].grid()

        # Frequency-domain Infrared PPG signal
        xf, yf = fft(ired_v1[i], fs)
        line10, = axes[1, 1].semilogy(xf, yf, label='Normal', color='blue')
        xf, yf = fft(ired_v3[i], fs)
        line11, = axes[1, 1].semilogy(xf, yf, label='Breathless', color='red')
        xf, yf = fft(ired_v5[i], fs)
        line12, = axes[1, 1].semilogy(xf, yf, label='Heavy', color='green')
        axes[1, 1].set_xlabel('Frequency [Hz]')
        axes[1, 1].set_ylabel('PPG FFT')
        axes[1, 1].set_title(f'Infrared')
        axes[1, 1].grid()

        plt.tight_layout()

        # Adding CheckButtons inside each legend for interactivity
        all_lines = [[line1, line2, line3], [line4, line5, line6], [line7, line8, line9], [line10, line11, line12]]
        legend_titles = ["Red", "Infrared", "Red FFT", "Infrared FFT"]

        for ax, lines, title in zip(axes.flatten(), all_lines, legend_titles):
            # Remove any None lines (in case line3 is None)
            lines = [line for line in lines if line is not None]
            labels = [line.get_label() for line in lines]
            visibility = [line.get_visible() for line in lines]

            if labels:
                legend = ax.legend(title=title)
                rax = plt.gca().inset_axes([0.1, 0.1, 0.2, 0.2], transform=legend.get_frame().get_transform())
                check = CheckButtons(rax, labels, visibility)


                def toggle_visibility(label, lines=lines, labels=labels):
                    index = labels.index(label)
                    lines[index].set_visible(not lines[index].get_visible())
                    plt.draw()


                check.on_clicked(toggle_visibility)

        plt.show()
