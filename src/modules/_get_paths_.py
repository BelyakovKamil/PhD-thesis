import os
from pathlib import Path

# Все именна переменных с путями должны начинаться на "path_"

path_base = Path(os.path.abspath(os.getcwd()))
# print("basedir", basedir)

# Путь до папки /TEMPLATES
path_templates = path_base / 'TEMPLATES'
# Путь до файла /TEMPLATES/data
path_data_templ = path_templates / 'data'
# Путь до файла /TEMPLATES/data_header
path_dataHeader_templ = path_templates / 'data_header'
# Путь до файла /TEMPLATES/info_header
path_infoHeader_templ = path_templates / 'info_header'
# Путь до файла /TEMPLATES/samples_header
path_sampleHeader_templ = path_templates / 'samples_header'


# Путь до папки /Measurements
path_measurements = path_base / 'Measurements'

# Путь до папки /Measurements/Original
path_origin_measurements = path_measurements / 'Original'
# Путь до папки /Measurements/Original/Normal
path_norm_orig_measure = path_origin_measurements / 'Normal'
# Путь до папки /Measurements/Original/Defective
path_defect_orig_measure = path_origin_measurements / 'Defective'

# Путь до папки /Measurements/Calculations
path_calc_measurements = path_measurements / 'Calculations'

# Путь до папки /Measurements/Calculations/Normal
path_norm_calc_measure = path_calc_measurements / 'Normal'
# Путь до папки /Measurements/Calculations/Normal/Averaged
path_avg_norm_calc_measure = path_norm_calc_measure / 'Averaged'
# Путь до папки /Measurements/Calculations/Normal/Summed
path_sum_norm_calc_measure = path_norm_calc_measure / 'Summed'

# Путь до папки /Measurements/Calculations/Defective
path_defect_calc_measure = path_calc_measurements / 'Defective'
# Путь до папки /Measurements/Calculations/Normal/Averaged
path_avg_defect_calc_measure = path_defect_calc_measure / 'Averaged'
# Путь до папки /Measurements/Calculations/Normal/Summed
path_sum_defect_calc_measure = path_defect_calc_measure / 'Summed'

# Путь до папки /Graphs
path_graphs = path_base / 'Graphs'
# Путь до папки /Graphs/Combined
path_comb_graphs = path_graphs / 'Combined'

# Путь до папки с временными графиками: /Graphs/Combined/TimeFreq
path_timefreq_comb_graphs = path_comb_graphs / 'TimeFreq'
# Путь до папки с временными графиками: /Graphs/Combined/TimeFreq/Defective
path_defect_timefreq_comb_graphs = path_timefreq_comb_graphs / 'Defective'
# Путь до папки с временными графиками: /Graphs/Combined/TimeFreq/Normal
path_norm_timefreq_comb_graphs = path_timefreq_comb_graphs / 'Normal'

# Путь до папки с временными графиками: /Graphs/Combined/Time
path_time_comb_graphs = path_comb_graphs / 'Time'
# Путь до папки с временными графиками: /Graphs/Combined/Time/Defective
path_defect_time_comb_graphs = path_time_comb_graphs / 'Defective'
# Путь до папки с временными графиками: /Graphs/Combined/Time/Normal
path_norm_time_comb_graphs = path_time_comb_graphs / 'Normal'

# Путь до папки с частотными графиками: /Graphs/Combined/Frequerency
path_freq_comb_graphs = path_comb_graphs / 'Frequerency'
# Путь до папки с частотными графиками: /Graphs/Combined/Frequerency/Defective
path_defect_freq_comb_graphs = path_freq_comb_graphs / 'Defective'
# Путь до папки с частотными графиками: /Graphs/Combined/Frequerency/Normal
path_norm_freq_comb_graphs = path_freq_comb_graphs / 'Normal'

# Путь до папки /Graphs/Individual
path_indv_graphs = path_graphs / 'Individual'

# Путь до папки с временными графиками: /Graphs/Individual/TimeFreq
path_timefreq_indv_graphs = path_indv_graphs / 'TimeFreq'
# Путь до папки с временными графиками: /Graphs/Individual/TimeFreq/Defective
path_defect_timefreq_indv_graphs = path_timefreq_indv_graphs / 'Defective'
# Путь до папки с временными графиками: /Graphs/Individual/TimeFreq/Normal
path_norm_timefreq_indv_graphs = path_timefreq_indv_graphs / 'Normal'

# Путь до папки с временными графиками: /Graphs/Individual/Time
path_time_indv_graphs = path_indv_graphs / 'Time'
# Путь до папки с временными графиками: /Graphs/Individual/Time/Defective
path_defect_time_indv_graphs = path_time_indv_graphs / 'Defective'
# Путь до папки с временными графиками: /Graphs/Individual/Time/Normal
path_norm_time_indv_graphs = path_time_indv_graphs / 'Normal'

# Путь до папки с частотными графиками: /Graphs/Individual/Frequerency
path_freq_indv_graphs = path_indv_graphs / 'Frequerency'
# Путь до папки с частотными графиками: /Graphs/Individual/Frequerency/Defective
path_defect_freq_indv_graphs = path_freq_indv_graphs / 'Defective'
# Путь до папки с частотными графиками: /Graphs/Individual/Frequerency/Normal
path_norm_freq_indv_graphs = path_freq_indv_graphs / 'Normal'


# # Путь до папки с временными графиками: /Graphs/TimeFreq
# path_time_freq_graphs = path_graphs / 'TimeFreq'
# # Путь до папки с временными графиками: /Graphs/Time
# path_time_graphs = path_graphs / 'Time'
# # Путь до папки с частотными графиками: /Graphs/Frequerency
# path_freq_graphs = path_graphs / 'Frequerency'