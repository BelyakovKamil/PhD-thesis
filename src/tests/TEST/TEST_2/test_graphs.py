import matplotlib.pyplot as plt
from src.modules import (
labviewmeasurements as lvm
)
from src.modules._imports_ import *

px = 1/plt.rcParams['figure.dpi']  # pixel in inches

def fourier_transform(x):
    N = len(x)  # количество точек в графике
    # rfft - делает преобразование Фурье только в действиетльной части (график у
    # нас действительные значения, без мнимых частей)
    res = sp.fft.rfft(x)
    freq = sp.fft.rfftfreq(N, 1 / N)
    # Нормализация спектра
    res = 1 / N * np.abs(res)
    res[1:] *= 2  # Удваиваем значение амплитуды всех гармоник за исключением 0-й
    return res, freq

graph1 = lvm.read_lvm(r"C:\Users\Windows10\PycharmProjects\LabView\src\tests"
                      r"\TEST\TEST_2\Graphs\test_10000_samples.lvm")
graph2 = lvm.read_lvm(r"C:\Users\Windows10\PycharmProjects\LabView\src\tests\TEST\TEST_2\Graphs\test_100000_samples.lvm")

res1, freq1 = fourier_transform(graph1.data)
res2, freq2 = fourier_transform(graph2.data)

fig, axis = plt.subplots(1, 2, figsize=(1920 * px, 1080 * px))
axis[0].plot(freq1, res1, 'b-')
axis[0].set_title(f"Кол-во точек {graph1.samples_count}")
axis[1].plot(freq2, res2)
axis[1].set_title(f"Кол-во точек {graph2.samples_count}")
plt.show()


