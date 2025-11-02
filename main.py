# import os
# import time
from src.modules._imports_ import *
from src.modules import measurements

# __name__ = "__test_main__"

if __name__ == "__main__":
    main_start_time = time.time()
    main_ps_start_time = time.process_time()
    measurements
    measurements_end_time = time.time()
    from src.modules import lvmplots
    lvmplots_end_time = time.time()
    main_ps_end_time = time.process_time()

    measurements_time = (measurements_end_time - main_start_time)*1000
    lvmplots_time = (lvmplots_end_time - measurements_end_time)*1000
    main_time = (lvmplots_end_time - main_start_time)*1000
    main_ps_time = (main_ps_end_time - main_ps_start_time)*1000

    print("Время выполнения модуля measurements {:.3f} мс".format(
        measurements_time))
    print("Время выполнения модуля lvmplots {:.3f} мс".format(lvmplots_time))
    print("Время выполнения модуля main {:.3f} мс".format(main_time))
    print("Процессорное время выполнения модуля main {:.3f} мс".format(
        main_ps_time))

if __name__ == "__test_main__":
    from src.tests.TEST.TEST_2 import test_graphs