import numpy as np
from pulp import *

#Definir el problema
problema_dieta = LpProblem("Problema_de_dieta", LpMinimize)