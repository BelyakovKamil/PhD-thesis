import matplotlib.pyplot as plt
import numpy as np
import os
from pathlib import Path

def test_show_plot(X, Y):
    plt.plot(X, Y)
    plt.grid()
    plt.show()
