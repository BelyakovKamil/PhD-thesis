from pathlib import Path
from src.modules import labviewmeasurements as lvm
from matplotlib import pyplot as plt
import numpy as np
from scipy.fft import rfft, rfftfreq

def val_prm_by_chg_case(param : str):
    for num, _char in enumerate(param):
        if num == 0:
            continue
        else:
            if (_char.isupper() and param[num-1].islower()) or _char.isnumeric():
                return (param[num:]).lower()

def name_prm_by_chg_case(param : str):
    for num, _char in enumerate(param):
        if num == 0:
            continue
        else:
            if (_char.isupper() and param[num-1].islower()) or _char.isnumeric():
                return (param[:num])

DEFAULT_LEN_PART_OF_NAMES = 8
DEFAULT_PART_OF_NAME = {
    "Название изолятора": ""
    , "Наличие дефекта": ""
    , "Место удара": ""
    , "Место снятия показаний": ""
    , "Мощность лазера": ""
    , "Параметры виброметра": {
        "Скорость, мм/с": ""
        , "ФНЧ, кГц": ""
        , "ФВЧ": ""
    }
    , "Расстояние до изолятора": ""
    , "Частота дискретизации": ""
}

test_name = r'ИОС-35-500-01УХЛ1_35#ДефНет#КЛ#СВ_КЛ_Р#LPW50#V20_LP22_HPY' \
            r'#Dist960#Rate100000'

part_of_names = test_name.split("#")
part_of_vibrometer_prm = part_of_names[5].split("_")

try:
    if len(part_of_names) == DEFAULT_LEN_PART_OF_NAMES:
        DEFAULT_PART_OF_NAME["Название изолятора"] = part_of_names[0]
        DEFAULT_PART_OF_NAME["Наличие дефекта"] = part_of_names[1]
        DEFAULT_PART_OF_NAME["Место удара"] = part_of_names[2]
        DEFAULT_PART_OF_NAME["Место снятия показаний"] = part_of_names[3]
        DEFAULT_PART_OF_NAME["Мощность лазера"] = part_of_names[4]

        DEFAULT_PART_OF_NAME["Расстояние до изолятора"] = part_of_names[6]
        DEFAULT_PART_OF_NAME["Частота дискретизации"] = part_of_names[7]

        DEFAULT_PART_OF_NAME["Параметры виброметра"]["Скорость, мм/с"] = \
            part_of_vibrometer_prm[0]
        DEFAULT_PART_OF_NAME["Параметры виброметра"]["ФНЧ, кГц"] = \
            part_of_vibrometer_prm[1]
        DEFAULT_PART_OF_NAME["Параметры виброметра"]["ФВЧ"] = \
            part_of_vibrometer_prm[2]

    else:
        raise  IndexError
except IndexError:
    print(f"""Ошибка в названии файла! Отсутствуют некоторые части!
Всего: {len(part_of_names)}. Должно быть: {DEFAULT_LEN_PART_OF_NAMES}.
""")

print(DEFAULT_PART_OF_NAME)

path_avg = Path(r'C:\Users\Windows10\PycharmProjects\LabView'
                r'\Measurements\Averaged'
                r'\ИОС-35-500-01УХЛ1_35#КЛ#В_КЛ_Р#LPW52'
                r'#V20_LP1_HPY#Dist960#.lvm')

lvm_file = lvm.read_lvm(path_avg)

x0 = lvm_file.x0
samples_count = lvm_file.samples_count
delta_x0 = lvm_file.delta_x0
data = lvm_file.data

t = np.arange(x0, samples_count * delta_x0, delta_x0)
t1 = np.linspace(x0, samples_count * delta_x0, num=samples_count, \
                 endpoint=False)

normilized_data = np.int16((data / data.max()) * 32767)

print(x0)
print(samples_count)
print(delta_x0)
print(data[0])
print(data[0:5])

fig, axs = plt.subplots(3)
fig.suptitle('Vertically stacked subplots')

plt.subplot(1, 3, 1)
plt.plot(t, data)
plt.subplot(1, 3, 2)
plt.plot(t1, data)
plt.subplot(1, 3, 3)
plt.plot(t, normilized_data)
plt.grid()
plt.show()

yf_1 = rfft(data)
yf_2 = rfft(normilized_data)

xf = rfftfreq(samples_count)


plt.subplot(1, 2, 1)
plt.plot(xf, np.abs(yf_1))
plt.subplot(1, 2, 2)
plt.plot(xf, np.abs(yf_2))
plt.show()