# import matplotlib.pyplot as plt
# import numpy as np
# import scipy as sp
# import os
# import matplotlib as mpl

from src.modules._imports_ import *
from src.modules import (
_get_paths_ as directories,
labviewmeasurements as lvm
)

# настройки для matplotlib
mpl.rcParams["savefig.format"] = "pdf"
mpl.rcParams['figure.constrained_layout.use'] = True
mpl.layout_engine.ConstrainedLayoutEngine
px = 1/plt.rcParams['figure.dpi']  # pixel in inches

NORM = "#Norm"
DEFC = "#Defect"

AVG = "#AVG"
SUM = "#SUM"
STR_AVG = f"{AVG}.lvm"
STR_SUM = f"{SUM}.lvm"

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

# Цвета
colors = ['b', 'g', 'r', 'c', 'm', 'y']

# По всем пластинам каждой точки усредненных нормальных пластин
for point_num in range(4):
    # Строим основную фигуру
    main_figure = plt.figure(layout='constrained',
                             figsize=(1920 * px, 1080 * px))
    subfigures = main_figure.subfigures(1, 2, wspace=0.07)
    axis_time = subfigures[0].subplots(3, 2)
    axis_freq = subfigures[1].subplots(3, 2)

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

        path_avg = directories.path_avg_norm_calc_measure / file_name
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

    save_file_name = f"{save_file_name}{AVG}{NORM}#TimeFreq#Comb"
    path_save_plot = directories.path_norm_timefreq_comb_graphs / \
                     save_file_name
    main_figure.savefig(fname=path_save_plot, bbox_inches="tight")
    plt.savefig(fname=path_save_plot, bbox_inches="tight")

    extent = subfigures[0].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{AVG}{NORM}#Time#Comb"
    path_save_plot = directories.path_norm_time_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[0].dpi,
                        bbox_inches=extent)

    extent = subfigures[1].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{AVG}{NORM}#Freq#Comb"
    path_save_plot = directories.path_norm_freq_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[1].dpi,
                        bbox_inches=extent)


# По всем пластинам каждой точки для суммированных нормальных пластин
for point_num in range(4):
    # Строим основную фигуру
    main_figure = plt.figure(layout='constrained',
                             figsize=(1920 * px, 1080 * px))
    subfigures = main_figure.subfigures(1, 2, wspace=0.07)
    axis_time = subfigures[0].subplots(3, 2)
    axis_freq = subfigures[1].subplots(3, 2)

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

        path_sum = directories.path_sum_norm_calc_measure / file_name
        sum_data = lvm.read_lvm(path_sum).data
        res_data, freq_data = fourier_transform(sum_data)

        axis_time[i, j].plot(X_TIME, sum_data, color=colors[plate_num], label=file_name_parts[0])
        axis_time[i, j].grid(linewidth=0.5)
        axis_time[i, j].legend()
        axis_time[i, j].set_title(f"Суммированный график {plate_num_txt}"
                                  f"-{point_num_txt}")

        axis_freq[i, j].plot(freq_data, res_data, color=colors[plate_num],
                             label=file_name_parts[0])
        axis_freq[i, j].grid(linewidth=0.5)
        axis_freq[i, j].legend()
        axis_freq[i, j].set_title(f"Спектр суммированного графика"
                                  f" {plate_num_txt}"
                                  f"-{point_num_txt}")
        j += 1
        if j == 2:
            i, j = i+1, 0

    save_file_name = f"{save_file_name}{SUM}{NORM}#TimeFreq#Comb"
    path_save_plot = directories.path_norm_timefreq_comb_graphs / \
                     save_file_name
    main_figure.savefig(fname=path_save_plot, bbox_inches="tight")
    plt.savefig(fname=path_save_plot, bbox_inches="tight")

    extent = subfigures[0].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{SUM}{NORM}#Time#Comb"
    path_save_plot = directories.path_norm_time_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[0].dpi,
                        bbox_inches=extent)

    extent = subfigures[1].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{SUM}{NORM}#Freq#Comb"
    path_save_plot = directories.path_norm_freq_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[1].dpi,
                        bbox_inches=extent)


# По всем пластинам каждой точки усредненных дефектных пластин
for point_num in range(4):
    # Строим основную фигуру
    main_figure = plt.figure(layout='constrained',
                             figsize=(1920 * px, 1080 * px))
    subfigures = main_figure.subfigures(1, 2, wspace=0.07)
    axis_time = subfigures[0].subplots(3, 2)
    axis_freq = subfigures[1].subplots(3, 2)

    point_num_txt = point_num + 1
    save_file_name = f"Измерения в точке {point_num_txt}"
    subfigures[0].suptitle(save_file_name)
    subfigures[1].suptitle( f"Спектры в точке {point_num_txt}")
    # fig_time.suptitle(save_file_name)
    i, j = 0, 0
    for plate_num in range(3):
        plate_num_txt = plate_num + 1
        # Сделали текстом номер текущей пластины и точки
        file_name_parts[0] = f'{plate_num_txt}-{point_num_txt}'
        # Собрали нужное имя файла
        file_name = "#".join(file_name_parts)

        path_avg = directories.path_avg_defect_calc_measure / file_name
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

    save_file_name = f"{save_file_name}{AVG}{DEFC}#TimeFreq#Comb"
    path_save_plot = directories.path_defect_timefreq_comb_graphs / \
                     save_file_name
    main_figure.savefig(fname=path_save_plot, bbox_inches="tight")
    plt.savefig(fname=path_save_plot, bbox_inches="tight")

    extent = subfigures[0].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{AVG}{DEFC}#Time#Comb"
    path_save_plot = directories.path_defect_time_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[0].dpi,
                        bbox_inches=extent)

    extent = subfigures[1].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{AVG}{DEFC}#Freq#Comb"
    path_save_plot = directories.path_defect_freq_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[1].dpi,
                        bbox_inches=extent)


# По всем пластинам каждой точки суммированных дефектных пластин
for point_num in range(4):
    # Строим основную фигуру
    main_figure = plt.figure(layout='constrained',
                             figsize=(1920 * px, 1080 * px))
    subfigures = main_figure.subfigures(1, 2, wspace=0.07)
    axis_time = subfigures[0].subplots(3, 2)
    axis_freq = subfigures[1].subplots(3, 2)

    point_num_txt = point_num + 1
    save_file_name = f"Измерения в точке {point_num_txt}"
    subfigures[0].suptitle(save_file_name)
    subfigures[1].suptitle( f"Спектры в точке {point_num_txt}")
    # fig_time.suptitle(save_file_name)
    i, j = 0, 0
    for plate_num in range(3):
        plate_num_txt = plate_num + 1
        # Сделали текстом номер текущей пластины и точки
        file_name_parts[0] = f'{plate_num_txt}-{point_num_txt}'
        # Собрали нужное имя файла
        file_name = "#".join(file_name_parts)

        path_sum = directories.path_sum_defect_calc_measure / file_name
        sum_data = lvm.read_lvm(path_sum).data
        res_data, freq_data = fourier_transform(sum_data)

        axis_time[i, j].plot(X_TIME, sum_data, color=colors[plate_num], label=file_name_parts[0])
        axis_time[i, j].grid(linewidth=0.5)
        axis_time[i, j].legend()
        axis_time[i, j].set_title(f"Суммированный график {plate_num_txt}"
                                  f"-{point_num_txt}")

        axis_freq[i, j].plot(freq_data, res_data, color=colors[plate_num],
                             label=file_name_parts[0])
        axis_freq[i, j].grid(linewidth=0.5)
        axis_freq[i, j].legend()
        axis_freq[i, j].set_title(f"Спектр суммированного графика"
                                  f" {plate_num_txt}"
                                  f"-{point_num_txt}")
        j += 1
        if j == 2:
            i, j = i+1, 0

    save_file_name = f"{save_file_name}{SUM}{DEFC}#TimeFreq#Comb"
    path_save_plot = directories.path_defect_timefreq_comb_graphs / \
                     save_file_name
    main_figure.savefig(fname=path_save_plot, bbox_inches="tight")
    plt.savefig(fname=path_save_plot, bbox_inches="tight")

    extent = subfigures[0].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{SUM}{DEFC}#Time#Comb"
    path_save_plot = directories.path_defect_time_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[0].dpi,
                        bbox_inches=extent)

    extent = subfigures[1].get_window_extent().transformed(
        main_figure.dpi_scale_trans.inverted())
    save_file_name = f"{save_file_name}{SUM}{DEFC}#Freq#Comb"
    path_save_plot = directories.path_defect_freq_comb_graphs / save_file_name
    main_figure.savefig(fname=path_save_plot, dpi=subfigures[1].dpi,
                        bbox_inches=extent)