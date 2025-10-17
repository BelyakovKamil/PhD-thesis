'''Данный модуль преднзначен для обработки оригинальных измерений
преобразовать в нужный. В данный момент реализовано два итоговых
измерения:
1) Усреденный;
2) Суммированный.'''

import os
from pathlib import Path
import numpy as np
from src.modules import (
_get_paths_ as directories,
labviewmeasurements as lvm
)






all_origin_measurements = os.listdir(directories.path_origin_measurements)

for origin_measurement in all_origin_measurements:
    _tmp_path = directories.path_origin_measurements / origin_measurement
    all_files = os.listdir(_tmp_path)
    for file in all_files:
        path_dir_file = _tmp_path / file
        if Path(path_dir_file).suffix != '.lvm':
            os.rename(path_dir_file, f'{path_dir_file}.lvm')

for origin_measurement in all_origin_measurements:
    _avg_file_name = origin_measurement + "#AVG"
    _sum_file_name = origin_measurement + "#SUM"
    _tmp_path = directories.path_origin_measurements / origin_measurement
    all_files = os.listdir(_tmp_path)
    # print(_tmp_path, len(all_files))
    # print()
    _tmp_lvm_file = lvm.read_lvm(_tmp_path / all_files[0])
    _samples_count = _tmp_lvm_file.samples_count
    avg_data = np.zeros(_samples_count)
    sum_data = np.zeros(_samples_count)
    for file in all_files:
        _tmp_file_path = _tmp_path / file
        lvm_file = lvm.read_lvm(_tmp_file_path)
        avg_data += lvm_file.data
        sum_data += lvm_file.data
    avg_data /= len(all_files)
    avg_lvm = lvm.LVM(samples_count=len(avg_data))
    sum_lvm = lvm.LVM(samples_count=len(sum_data))
    avg_lvm.data = avg_data
    sum_lvm.data = sum_data
    lvm.write_lvm(directories.path_averaged_calculations, avg_lvm, _avg_file_name)
    lvm.write_lvm(directories.path_summed_calculations, sum_lvm, _sum_file_name)

# print(avg_lvm.x0)
# print(avg_lvm.samples_count)
# print(avg_lvm.delta_x0)
# avg_lvm.plot()
