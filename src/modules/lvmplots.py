import matplotlib.pyplot as plt
import numpy as np
import scipy as sp
import os
from pathlib import Path
import matplotlib as mpl
from src.modules import (
_get_paths_ as directories,
labviewmeasurements as lvm
)

import src.tests.TEST.TestFunctions as TEST_FUN

# настройки для matplotlib
mpl.rcParams["savefig.format"] = "pdf"
mpl.rcParams['figure.constrained_layout.use'] = True
mpl.layout_engine.ConstrainedLayoutEngine
px = 1/plt.rcParams['figure.dpi']  # pixel in inches

STR_AVG = "#AVG.lvm"
STR_SUM = "#SUM.lvm"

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


# Получаем все папки в исходных графиках
all_origin_measurements = os.listdir(directories.path_origin_measurements)
# Получили первую папку
folder_name = all_origin_measurements[0]

# Забрали данные из 1-го исходного графика
# print(directories.path_origin_measurements / folder_name /
#                            "1.lvm")
origin_lvm = lvm.read_lvm(directories.path_origin_measurements / folder_name /
                           "1.lvm");
origin_data = origin_lvm.data
X_TIME = np.arange(origin_lvm.x0, origin_lvm.samples_count * origin_lvm.delta_x0,
                   origin_lvm.delta_x0)

avg_lvm = lvm.read_lvm(directories.path_averaged_calculations / (folder_name +
                                                                 STR_AVG))
avg_data = avg_lvm.data

sum_lvm = lvm.read_lvm(directories.path_summed_calculations / (folder_name +
                                                               STR_SUM))
sum_data = sum_lvm.data


normalized_tone = np.int16((avg_data / avg_data.max()) * 32767)

N = len(avg_data) # количество точек в графике
# rfft - делает преобразование Фурье только в действиетльной части (график у
# нас действительные значения, без мнимых частей)
res = sp.fft.rfft(avg_data)
freq = sp.fft.rfftfreq(N, 1 / N)

 # Нормализация спектра
res = 1/N * np.abs(res)
res[1:] *= 2# Удваиваем значение амплитуды всех гармоник за исключением 0-й




# freq = freq[:N // 2]
# res = 2.0/N * np.abs(res[:N//2]) # 2.0/N - нормализация


# res = sp.fft.fft(normalized_tone)
# freq = sp.fft.fftfreq(len(normalized_tone), 1 / len(X_TIME))

#
# figure, axis = plt.subplots(2)
# axis[0].plot(freq, np.abs(res))
# axis[1].bar(freq, np.abs(res), width=5)
# plt.show()
# exit(0)

# TEST_FUN.test_show_plot(xf, np.abs(yf))

# print(len(origin_data), origin_data[0:12])
# print(len(avg_data), avg_data[0:10])
# print(len(sum_data), sum_data[0:10])
#
# print(len(X_TIME), X_TIME[0:10])

# figure, axis = plt.subplots(3, 2)
#
# axis[0, 0].plot(X_TIME, origin_data, color="r")
# axis[0, 0].grid(linewidth = 0.5)
# axis[0, 0].set_title("Исходный. 1-1")
#
# axis[0, 1].plot(X_TIME, avg_data, color="g")
# axis[0, 1].grid(linewidth = 0.5)
# axis[0, 1].set_title("Усредененый. 1-1")
#
# axis[1, 0].plot(X_TIME, sum_data, color="b")
# axis[1, 0].grid(linewidth = 0.5)
# axis[1, 0].set_title("Суммарный. 1-1")
#
# axis[1, 1].plot(X_TIME, origin_data, color="r", label="Исходный", alpha = 0.3)
# axis[1, 1].plot(X_TIME, avg_data, color="g", label="Усредененый", alpha = 0.4)
# axis[1, 1].plot(X_TIME, sum_data, color="b", label="Суммарный", alpha = 0.1)
# axis[1, 1].legend()
# axis[1, 1].grid(linewidth = 0.5)
# axis[1, 1].set_title("Совмещенные графики (все). 1-1")
#
# axis[2, 0].plot(X_TIME, origin_data, color="r", label="Исходный", alpha = 0.3)
# axis[2, 0].plot(X_TIME, avg_data, color="g", label="Усредененый", alpha = 0.4)
# axis[2, 0].legend()
# axis[2, 0].grid(linewidth = 0.5)
# axis[2, 0].set_title("Совмещенные графики (ORIG и AVG). 1-1")

# plt.plot(X_TIME, origin_data, color="r", label="Исходный")
# plt.plot(X_TIME, avg_data, color="g", label="Усредененый")
# plt.plot(X_TIME, sum_data, color="b", label="Суммарный")

# plt.xlabel("Время")
# plt.ylabel("Volts")
# plt.title("График пластины 1 и точки 1. 1-1")

#plt.show()

all_avg_calc_measurements = os.listdir(directories.path_averaged_calculations)
file_name_parts = all_avg_calc_measurements[0].split("#")
# print(file_name_parts)
file_name_parts[0] = "2-1"
# print("#".join(file_name_parts))

# По всем точкам каждой пластины
for plate_num in range(1,7):
    break
    for point_num in range(1,5):
        pass
        # print(f'{plate_num}-{point_num}')

# Цвета
colors = ['b', 'g', 'r', 'c', 'm', 'y']

# Строим основную фигуру
main_figure = plt.figure(layout='constrained', figsize=(1920 * px, 1080 * px))
subfigures = main_figure.subfigures(1, 2, wspace=0.07)

# По всем пластинам каждой точки
for point_num in range(4):
    axis_time = subfigures[0].subplots(3, 2)
    axis_freq = subfigures[1].subplots(3, 2)

    # fig_time, axis_time = subfigures[0].subplots(3, 2, figsize=(1920 * px,
    #                                                             1080 * px))
    # fig_freq, axis_freq = plt.subplots(3, 2, figsize=(1920 * px, 1080 * px))

    point_num_txt = point_num + 1
    save_file_name = f"Измерения в точке {point_num_txt}"
    subfigures[0].suptitle(save_file_name)
    subfigures[1].suptitle( f"Спектры в точке {point_num_txt}")
    # fig_time.suptitle(save_file_name)
    i, j = 0, 0
    for plate_num in range(6):
        plate_num_txt = plate_num + 1
        # Сделали текстом номер текущей пластины и точки
        file_name_parts[0] = f'{plate_num_txt}-{point_num_txt}'
        # Собрали нужное имя файла
        file_name = "#".join(file_name_parts)


        path_avg = directories.path_averaged_calculations / file_name
        avg_data = lvm.read_lvm(path_avg).data
        res_data, freq_data = fourier_transform(avg_data)

        axis_time[i, j].plot(X_TIME, avg_data, color=colors[plate_num], label=file_name_parts[0])
        axis_time[i, j].grid(linewidth=0.5)
        axis_time[i, j].legend()
        axis_time[i, j].set_title(f"Усредненный график {plate_num_txt}"
                                  f"-{point_num_txt}")

        axis_freq[i, j].plot(freq_data, res_data, color=colors[plate_num],
                             label=file_name_parts[0])
        axis_freq[i, j].grid(linewidth=0.5)
        axis_freq[i, j].legend()
        axis_freq[i, j].set_title(f"Спектр усредненного графика"
                                  f" {plate_num_txt}"
                                  f"-{point_num_txt}")

        j += 1
        if j == 2:
            i, j = i+1, 0

    plt.subplots_adjust(left=0.04, right=0.96,
                        top=0.955, bottom=0.045,
                        wspace=0.09, hspace=0.348)

    save_file_name = f"{save_file_name}#AVG#FreqTime"
    path_save_plot = directories.path_time_freq_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, bbox_inches="tight")
    # plt.savefig(fname=path_save_plot, dpi=fig_time.dpi, bbox_inches="tight")

    extent = subfigures[0].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}#AVG#Time"
    path_save_plot = directories.path_time_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[0].dpi,
                        bbox_inches=extent)

    extent = subfigures[1].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}#AVG#Freq"
    path_save_plot = directories.path_freq_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[1].dpi,
                        bbox_inches=extent)

    plt.show()


    exit(0)

