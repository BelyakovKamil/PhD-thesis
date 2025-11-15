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
mpl.use('agg')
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

# Получаем все папки в исходных графиках
all_origin_measurements = os.listdir(directories.path_norm_orig_measure)
# Получили первую папку
folder_name = all_origin_measurements[0]
origin_lvm = lvm.read_lvm(directories.path_norm_orig_measure / folder_name /
                           "1.lvm")
X_TIME = np.arange(origin_lvm.x0, origin_lvm.samples_count * origin_lvm.delta_x0,
                   origin_lvm.delta_x0)

# Цвета
colors = ['b', 'g', 'r', 'c', 'm', 'y']

def plots_avg_norm():
    print("Я в 1-ой plots_avg_norm")
    all_avg_norm_calc_measurements = os.listdir(directories.path_avg_norm_calc_measure)
    file_name_parts_avg_norm = all_avg_norm_calc_measurements[0].split("#")
    # По всем пластинам каждой точки усредненных нормальных пластин
    for point_num in range(4):
        # Строим основную фигуру
        main_figure_avg_norm = plt.figure(layout='constrained',
                                 figsize=(1920 * px, 1080 * px))
        subfigures_avg_norm = main_figure_avg_norm.subfigures(1, 2, wspace=0.07)
        axis_time_avg_norm = subfigures_avg_norm[0].subplots(3, 2)
        axis_freq_avg_norm = subfigures_avg_norm[1].subplots(3, 2)

        point_num_txt = point_num + 1
        save_file_name_avg_norm = f"Измерения в точке {point_num_txt}"
        subfigures_avg_norm[0].suptitle(save_file_name_avg_norm)
        subfigures_avg_norm[1].suptitle( f"Спектры в точке {point_num_txt}")
        # fig_time.suptitle(save_file_name_avg_norm)
        i, j = 0, 0
        for plate_num in range(6):
            plate_num_txt = plate_num + 1
            # Сделали текстом номер текущей пластины и точки
            file_name_parts_avg_norm[0] = f'{plate_num_txt}-{point_num_txt}'
            # Собрали нужное имя файла
            file_name_avg_norm = "#".join(file_name_parts_avg_norm)

            path_avg = directories.path_avg_norm_calc_measure / file_name_avg_norm
            avg_data = lvm.read_lvm(path_avg).data
            res_data, freq_data = fourier_transform(avg_data)

            axis_time_avg_norm[i, j].plot(X_TIME, avg_data, color=colors[plate_num], label=file_name_parts_avg_norm[0])
            axis_time_avg_norm[i, j].grid(linewidth=0.5)
            axis_time_avg_norm[i, j].legend(loc='upper right')
            axis_time_avg_norm[i, j].set_title(f"Усредненный график {plate_num_txt}"
                                      f"-{point_num_txt}")

            axis_freq_avg_norm[i, j].bar(freq_data, res_data, color=colors[plate_num],
                                 label=file_name_parts_avg_norm[0])
            axis_freq_avg_norm[i, j].grid(linewidth=0.5)
            axis_freq_avg_norm[i, j].legend(loc='upper right')
            axis_freq_avg_norm[i, j].set_title(f"Спектр усредненного графика"
                                      f" {plate_num_txt}"
                                      f"-{point_num_txt}")
            j += 1
            if j == 2:
                i, j = i+1, 0

        save_file_name_avg_norm = f"{save_file_name_avg_norm}{AVG}{NORM}#TimeFreq#Comb"
        path_save_plot = directories.path_norm_timefreq_comb_graphs / \
                         save_file_name_avg_norm
        main_figure_avg_norm.savefig(fname=path_save_plot, bbox_inches="tight")
        plt.savefig(fname=path_save_plot, bbox_inches="tight")

        extent = subfigures_avg_norm[0].get_window_extent().transformed(
            main_figure_avg_norm.dpi_scale_trans.inverted())
        save_file_name_avg_norm = f"{save_file_name_avg_norm}{AVG}{NORM}#Time#Comb"
        path_save_plot = directories.path_norm_time_comb_graphs / save_file_name_avg_norm
        main_figure_avg_norm.savefig(fname=path_save_plot, dpi=subfigures_avg_norm[0].dpi,
                            bbox_inches=extent)

        extent = subfigures_avg_norm[1].get_window_extent().transformed(
            main_figure_avg_norm.dpi_scale_trans.inverted())
        save_file_name_avg_norm = f"{save_file_name_avg_norm}{AVG}{NORM}#Freq#Comb"
        path_save_plot = directories.path_norm_freq_comb_graphs / save_file_name_avg_norm
        main_figure_avg_norm.savefig(fname=path_save_plot, dpi=subfigures_avg_norm[1].dpi,
                            bbox_inches=extent)

def plots_sum_norm():
    print("Я в 2-ой plots_sum_norm")
    all_sum_norm_calc_measurements = os.listdir(
        directories.path_sum_norm_calc_measure)
    file_name_parts_sum_norm = all_sum_norm_calc_measurements[0].split("#")
    # По всем пластинам каждой точки для суммированных нормальных пластин
    for point_num in range(4):
        # Строим основную фигуру
        main_figure_sum_norm = plt.figure(layout='constrained',
                                 figsize=(1920 * px, 1080 * px))
        subfigures_sum_norm = main_figure_sum_norm.subfigures(1, 2,
                                                              wspace=0.07)
        axis_time_sum_norm = subfigures_sum_norm[0].subplots(3, 2)
        axis_freq_sum_norm = subfigures_sum_norm[1].subplots(3, 2)

        point_num_txt = point_num + 1
        save_file_name_sum_norm = f"Измерения в точке {point_num_txt}"
        subfigures_sum_norm[0].suptitle(save_file_name_sum_norm)
        subfigures_sum_norm[1].suptitle( f"Спектры в точке {point_num_txt}")
        # fig_time.suptitle(save_file_name_sum_norm)
        i, j = 0, 0
        for plate_num in range(6):
            plate_num_txt = plate_num + 1
            # Сделали текстом номер текущей пластины и точки
            file_name_parts_sum_norm[0] = f'{plate_num_txt}-{point_num_txt}'
            # Собрали нужное имя файла
            file_name_sum_norm = "#".join(file_name_parts_sum_norm)

            path_sum = directories.path_sum_norm_calc_measure / file_name_sum_norm
            sum_data = lvm.read_lvm(path_sum).data
            res_data, freq_data = fourier_transform(sum_data)

            axis_time_sum_norm[i, j].plot(X_TIME, sum_data, color=colors[plate_num], label=file_name_parts_sum_norm[0])
            axis_time_sum_norm[i, j].grid(linewidth=0.5)
            axis_time_sum_norm[i, j].legend(loc='upper right')
            axis_time_sum_norm[i, j].set_title(f"Суммированный график {plate_num_txt}"
                                      f"-{point_num_txt}")

            axis_freq_sum_norm[i, j].bar(freq_data, res_data, color=colors[plate_num],
                                 label=file_name_parts_sum_norm[0])
            axis_freq_sum_norm[i, j].grid(linewidth=0.5)
            axis_freq_sum_norm[i, j].legend(loc='upper right')
            axis_freq_sum_norm[i, j].set_title(f"Спектр суммированного графика"
                                      f" {plate_num_txt}"
                                      f"-{point_num_txt}")
            j += 1
            if j == 2:
                i, j = i+1, 0

        save_file_name_sum_norm = f"{save_file_name_sum_norm}{SUM}{NORM}#TimeFreq#Comb"
        path_save_plot = directories.path_norm_timefreq_comb_graphs / \
                         save_file_name_sum_norm
        main_figure_sum_norm.savefig(fname=path_save_plot, bbox_inches="tight")
        plt.savefig(fname=path_save_plot, bbox_inches="tight")

        extent = subfigures_sum_norm[0].get_window_extent().transformed(
            main_figure_sum_norm.dpi_scale_trans.inverted())
        save_file_name_sum_norm = f"{save_file_name_sum_norm}{SUM}{NORM}#Time#Comb"
        path_save_plot = directories.path_norm_time_comb_graphs / save_file_name_sum_norm
        main_figure_sum_norm.savefig(fname=path_save_plot, dpi=subfigures_sum_norm[0].dpi,
                            bbox_inches=extent)

        extent = subfigures_sum_norm[1].get_window_extent().transformed(
            main_figure_sum_norm.dpi_scale_trans.inverted())
        save_file_name_sum_norm = f"{save_file_name_sum_norm}{SUM}{NORM}#Freq#Comb"
        path_save_plot = directories.path_norm_freq_comb_graphs / save_file_name_sum_norm
        main_figure_sum_norm.savefig(fname=path_save_plot, dpi=subfigures_sum_norm[1].dpi,
                            bbox_inches=extent)

def plots_avg_defect():
    print("Я в 3-ей plots_avg_defect")
    all_avg_defect_calc_measurements = os.listdir(
        directories.path_avg_defect_calc_measure)
    file_name_parts_avg_defect = all_avg_defect_calc_measurements[0].split("#")
    # По всем пластинам каждой точки усредненных дефектных пластин
    for point_num in range(4):
        # Строим основную фигуру
        main_figure_avg_defect = plt.figure(layout='constrained',
                                 figsize=(1920 * px, 1080 * px))
        subfigures_avg_defect = main_figure_avg_defect.subfigures(1, 2,
                                                              wspace=0.07)
        axis_time_avg_defect = subfigures_avg_defect[0].subplots(3, 2)
        axis_freq_avg_defect = subfigures_avg_defect[1].subplots(3, 2)

        point_num_txt = point_num + 1
        save_file_name_avg_defect = f"Измерения в точке {point_num_txt}"
        subfigures_avg_defect[0].suptitle(save_file_name_avg_defect)
        subfigures_avg_defect[1].suptitle( f"Спектры в точке {point_num_txt}")
        # fig_time.suptitle(save_file_name_avg_defect)
        i, j = 0, 0
        for plate_num in range(3):
            plate_num_txt = plate_num + 1
            # Сделали текстом номер текущей пластины и точки
            file_name_parts_avg_defect[0] = f'{plate_num_txt}-{point_num_txt}'
            # Собрали нужное имя файла
            file_name_avg_defect = "#".join(file_name_parts_avg_defect)

            path_avg = directories.path_avg_defect_calc_measure / file_name_avg_defect
            avg_data = lvm.read_lvm(path_avg).data
            res_data, freq_data = fourier_transform(avg_data)

            axis_time_avg_defect[i, j].plot(X_TIME, avg_data, color=colors[plate_num], label=file_name_parts_avg_defect[0])
            axis_time_avg_defect[i, j].grid(linewidth=0.5)
            axis_time_avg_defect[i, j].legend(loc='upper right')
            axis_time_avg_defect[i, j].set_title(f"Усредненный график {plate_num_txt}"
                                      f"-{point_num_txt}")

            axis_freq_avg_defect[i, j].bar(freq_data, res_data, color=colors[plate_num],
                                 label=file_name_parts_avg_defect[0])
            axis_freq_avg_defect[i, j].grid(linewidth=0.5)
            axis_freq_avg_defect[i, j].legend(loc='upper right')
            axis_freq_avg_defect[i, j].set_title(f"Спектр усредненного графика"
                                      f" {plate_num_txt}"
                                      f"-{point_num_txt}")
            j += 1
            if j == 2:
                i, j = i+1, 0

        save_file_name_avg_defect = f"{save_file_name_avg_defect}{AVG}{DEFC}#TimeFreq#Comb"
        path_save_plot = directories.path_defect_timefreq_comb_graphs / \
                         save_file_name_avg_defect
        main_figure_avg_defect.savefig(fname=path_save_plot, bbox_inches="tight")
        plt.savefig(fname=path_save_plot, bbox_inches="tight")

        extent = subfigures_avg_defect[0].get_window_extent().transformed(
            main_figure_avg_defect.dpi_scale_trans.inverted())
        save_file_name_avg_defect = f"{save_file_name_avg_defect}{AVG}{DEFC}#Time#Comb"
        path_save_plot = directories.path_defect_time_comb_graphs / save_file_name_avg_defect
        main_figure_avg_defect.savefig(fname=path_save_plot, dpi=subfigures_avg_defect[0].dpi,
                            bbox_inches=extent)

        extent = subfigures_avg_defect[1].get_window_extent().transformed(
            main_figure_avg_defect.dpi_scale_trans.inverted())
        save_file_name_avg_defect = f"{save_file_name_avg_defect}{AVG}{DEFC}#Freq#Comb"
        path_save_plot = directories.path_defect_freq_comb_graphs / save_file_name_avg_defect
        main_figure_avg_defect.savefig(fname=path_save_plot, dpi=subfigures_avg_defect[1].dpi,
                            bbox_inches=extent)

def plots_sum_defect():
    print("Я в 4-ой plots_sum_defect")
    all_sum_defect_calc_measurements = os.listdir(
        directories.path_sum_defect_calc_measure)
    file_name_parts_sum_defect = all_sum_defect_calc_measurements[0].split("#")
    # По всем пластинам каждой точки суммированных дефектных пластин
    for point_num in range(4):
        # Строим основную фигуру
        main_figure_sum_defect = plt.figure(layout='constrained',
                                 figsize=(1920 * px, 1080 * px))
        subfigures_sum_defect = main_figure_sum_defect.subfigures(1, 2,
                                                                wspace=0.07)
        axis_time_sum_defect = subfigures_sum_defect[0].subplots(3, 2)
        axis_freq_sum_defect = subfigures_sum_defect[1].subplots(3, 2)

        point_num_txt = point_num + 1
        save_file_name_sum_defect = f"Измерения в точке {point_num_txt}"
        subfigures_sum_defect[0].suptitle(save_file_name_sum_defect)
        subfigures_sum_defect[1].suptitle( f"Спектры в точке {point_num_txt}")
        # fig_time.suptitle(save_file_name_sum_defect)
        i, j = 0, 0
        for plate_num in range(3):
            plate_num_txt = plate_num + 1
            # Сделали текстом номер текущей пластины и точки
            file_name_parts_sum_defect[0] = f'{plate_num_txt}-{point_num_txt}'
            # Собрали нужное имя файла
            file_name_sum_defect = "#".join(file_name_parts_sum_defect)

            path_sum = directories.path_sum_defect_calc_measure / file_name_sum_defect
            sum_data = lvm.read_lvm(path_sum).data
            res_data, freq_data = fourier_transform(sum_data)

            axis_time_sum_defect[i, j].plot(X_TIME, sum_data, color=colors[plate_num], label=file_name_parts_sum_defect[0])
            axis_time_sum_defect[i, j].grid(linewidth=0.5)
            axis_time_sum_defect[i, j].legend(loc='upper right')
            axis_time_sum_defect[i, j].set_title(f"Суммированный график {plate_num_txt}"
                                      f"-{point_num_txt}")

            axis_freq_sum_defect[i, j].bar(freq_data, res_data, color=colors[plate_num],
                                 label=file_name_parts_sum_defect[0])
            axis_freq_sum_defect[i, j].grid(linewidth=0.5)
            axis_freq_sum_defect[i, j].legend(loc='upper right')
            axis_freq_sum_defect[i, j].set_title(f"Спектр суммированного графика"
                                      f" {plate_num_txt}"
                                      f"-{point_num_txt}")
            j += 1
            if j == 2:
                i, j = i+1, 0

        save_file_name_sum_defect = f"{save_file_name_sum_defect}{SUM}{DEFC}#TimeFreq#Comb"
        path_save_plot = directories.path_defect_timefreq_comb_graphs / \
                         save_file_name_sum_defect
        main_figure_sum_defect.savefig(fname=path_save_plot, bbox_inches="tight")
        plt.savefig(fname=path_save_plot, bbox_inches="tight")

        extent = subfigures_sum_defect[0].get_window_extent().transformed(
            main_figure_sum_defect.dpi_scale_trans.inverted())
        save_file_name_sum_defect = f"{save_file_name_sum_defect}{SUM}{DEFC}#Time#Comb"
        path_save_plot = directories.path_defect_time_comb_graphs / save_file_name_sum_defect
        main_figure_sum_defect.savefig(fname=path_save_plot, dpi=subfigures_sum_defect[0].dpi,
                            bbox_inches=extent)

        extent = subfigures_sum_defect[1].get_window_extent().transformed(
            main_figure_sum_defect.dpi_scale_trans.inverted())
        save_file_name_sum_defect = f"{save_file_name_sum_defect}{SUM}{DEFC}#Freq#Comb"
        path_save_plot = directories.path_defect_freq_comb_graphs / save_file_name_sum_defect
        main_figure_sum_defect.savefig(fname=path_save_plot, dpi=subfigures_sum_defect[1].dpi,
                            bbox_inches=extent)


from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as executor:
    # Запуск задач асинхронно
    future1 = executor.submit(plots_avg_norm)
    future2 = executor.submit(plots_sum_norm)
    future3 = executor.submit(plots_avg_defect)
    future4 = executor.submit(plots_sum_defect)

# Ожидание результата и получение его
if future1.done():
    result1 = future1.result()

if future2.done():
    result2 = future2.result()

if future3.done():
    result3 = future3.result()

if future4.done():
    result4 = future4.result()