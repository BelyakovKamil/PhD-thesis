# import datetime
# from pathlib import Path
#
# import matplotlib.pyplot as plt
# import numpy as np

from src.modules._imports_ import *
from src.modules import _get_paths_ as directories
'''
Модуль LVM.


::Class LVM::
Класс для работы с файлом .lvm из LabView.
Сам файл состоит из трех разделов. Первые два раздела это заголовки:
1) Содержит системную информацию (версии writer'а и reader'а, пользователя и т.п.);
2) Содержит информацию по измерениям (ед. изм., временное разрешение,
кол-во точек данных).

Третий раздел - сами данные, их количество отражено во втором 
разделе-заголовке под параметром "Samples".

В классе семь основных свойств:
1) samples_count    - параметр "Samples" из второго раздела-заголовка;
2) x0               - параметр "X0" из второго раздела-заголовка;
3) delta_x0         - параметр "Delta_X" из второго раздела-заголовка;
4) data             - параметр "X_Value" из третьего раздела;
5) __info_header    - первый раздел-заголовок. Нужен для корректного 
создания итогового файла в моудле "measurements";
6) __data_header    - второй раздел-заголовок. Нужен для корректного 
создания итогового файла в моудле "measurements";
7) __samples_header - третий раздел. Нужен для корректного 
создания итогового файла в моудле "measurements";

::TODO:: не реализован метод plot для построения графиков

::method read_lvm::
Метод ворвзращает объект класса LVM.
Для этого методу необходимо передать аргумент Path, который является путем 
до файла .lvm

'''
class LVM:
    def __init__(self, samples_count=0, x0=0.0000000000000000E+0,
                 delta_x0=1.000000E-5, data=np.array([])):
        __date = datetime.datetime.now().strftime('%Y/%m/%d')
        __time = datetime.datetime.now().strftime('%H:%M:%S.%f')
        self.__samples_count = samples_count
        self.__x0 = x0
        self.__delta_x0 = delta_x0
        self.__data = data

        with open(directories.path_infoHeader_templ, 'r', encoding='UTF-8') as file:
            self.__info_header = file.read().format(date=__date, time=__time)

        with open(directories.path_dataHeader_templ, 'r', encoding='UTF-8') \
                as file:
            self.__data_header = file.read() \
                .format(date=__date, time=__time,
                        samples_count=self.__samples_count, \
                        x0=self.__x0, delta_x0=self.__delta_x0)

        with open(directories.path_sampleHeader_templ, 'r', encoding='UTF-8') as \
                file:
            self.__samples_header = file.read().format()

    @property
    def info_header(self):
        return self.__info_header

    @info_header.setter
    def info_header(self, info_header):
        self.__info_header = info_header

    @property
    def data_header(self):
        return self.__data_header

    @data_header.setter
    def data_header(self, data_header):
        self.__data_header = data_header

    @property
    def samples_header(self):
        return self.__samples_header

    @samples_header.setter
    def samples_header(self, samples_header):
        self.__samples_header = samples_header

    @property
    def samples_count(self):
        return self.__samples_count

    @samples_count.setter
    def samples_count(self, samples_count):
        self.__samples_count = samples_count

    @property
    def x0(self):
        return self.__x0

    @x0.setter
    def x0(self, x0):
        self.__x0 = x0

    @property
    def delta_x0(self):
        return self.__delta_x0

    @delta_x0.setter
    def delta_x0(self, delta_x0):
        self.__delta_x0 = delta_x0

    @property
    def data(self):
        return self.__data

    @data.setter
    def data(self, data):
        self.__data = data

    def plot(self):
        t = np.arange(self.__x0, self.__samples_count * self.__delta_x0,
                      self.__delta_x0)
        plt.plot(t, self.__data)
        plt.show()


def read_lvm(path: str) -> LVM:
    lvm = LVM()
    with open(path, 'r', encoding='UTF-8') as file:
        info_header = ''
        data_header = ''
        samples_header = ''
        data = []
        headers_cnt = 0
        samples_count = None
        x0 = None
        delta_x0 = None

        line = file.readline().strip(' \t\n')

        while line:
            if headers_cnt == 0 and line:
                info_header += f'{line}\t\n'
                if line == '***End_of_Header***':
                    headers_cnt += 1
                    line = file.readline().strip(' \t\n')

            if headers_cnt == 1 and line:
                data_header += f'{line}\t\n'
                if not samples_count:
                    samples_count = get_line_attribute(line, 'samples')
                if not x0:
                    x0 = get_line_attribute(line, 'x0')
                if not delta_x0:
                    delta_x0 = get_line_attribute(line, 'delta_x0')
                if line == '***End_of_Header***':
                    headers_cnt += 1
                    line = file.readline().strip(' \t\n')
                    samples_header += f'{line}\t\n'

            if headers_cnt == 2:
                for value in file.readlines():
                    try:
                        data.append(
                            float(value.strip(' \t\n').replace(',', '.')))
                    except Exception:
                        continue
                data = np.array(data)
                break

            line = file.readline().strip(' \t\n')

    if not samples_count:
        samples_count = 0
    if not x0:
        x0 = 0.0000000000000000E+0
    if not delta_x0:
        delta_x0 = 1.000000E-5

    lvm.info_header = info_header
    lvm.data_header = data_header
    lvm.samples_header = samples_header
    lvm.data = data
    lvm.samples_count = int(samples_count)
    lvm.x0 = float(x0)
    lvm.delta_x0 = float(delta_x0)
    return lvm


def get_line_attribute(line, attribute):
    line = line.replace(',', '.')
    if attribute.lower() in line.lower():
        return line.split('\t')[-1]


def write_lvm(path: str, lvm: LVM, file_name: str = 'test.lvm') -> None:
    file_name = Path(file_name)
    path = Path(path)
    if file_name.suffix.lower() != ".lvm":
        file_name = f'{file_name}.lvm'
    path = path / file_name
    with open(path, 'w', encoding="UTF-8") as file:
        file.write(lvm.info_header)
        file.write('\n')
        file.write(lvm.data_header)
        file.write('\n')
        file.write(lvm.samples_header)
        file.write('\n\t')
        for sample in lvm.data:
            file.write(str(sample) + '\t\n\t')


def update_smpls_cnt_in_data_header(cur_data_header, data):
    pass
