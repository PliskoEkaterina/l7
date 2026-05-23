import numpy as np
import csv

# Параметры сигнала
amplitude = 1.0
frequency = 1.0
sampling_rate = 1000
duration = 1.0
t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
signal = amplitude * np.sin(2 * np.pi * frequency * t)

with open('signal.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    # ✅ Добавляем заголовок (одна строка)
    writer.writerow(['Time', 'Value'])
    for time, value in zip(t, signal):
        writer.writerow([time, value])

print("Сигнал записан в файл 'signal.csv', тип сигнала: Синусоида")