import os
from pathlib import Path

# Все именна переменных с путями должны начинаться на "path_"

path_base = Path(os.path.abspath(os.getcwd()))
# print("basedir", basedir)


# Путь до папки /Measurements
path_measurements = path_base / 'Measurements'

# Путь до папки /Measurements/Original
path_origin_measurements = path_measurements / 'Original'
# Путь до папки /Measurements/Calculations
path_calculations = path_measurements / 'Calculations'

# Путь до папки /Measurements/Calculations/Averaged
path_averaged_calculations = path_calculations / 'Averaged'
# Путь до папки /Measurements/Calculations/Summed
path_summed_calculations = path_calculations / 'Summed'

# Путь до папки /Graphs
path_graphs = path_base / 'Graphs'

# Путь до папки с временными графиками: /Graphs/Time
path_time_graphs = path_graphs / 'Time'
# Путь до папки с частотными графиками: /Graphs/Frequerency
path_freq_graphs = path_graphs / 'Frequerency'