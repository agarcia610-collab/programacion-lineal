import numpy as np
from pulp import *

#Definir el problema
problema_dieta = LpProblem("Problema_de_dieta", LpMinimize)

#variables de decisión: unidades de 100g de cada alimento
pan = LpVariable("pan", lowBound=0)
leche = LpVariable("leche", lowBound=0)
carne = LpVariable("carne", lowBound=0)
vegetales = LpVariable("vegetales", lowBound=0)

#Definir la función objetivo: minimizar el costo total
problema_dieta += (0.15 * pan + 0.30 * leche + 0.80 * carne + 0.20 * vegetales, "Costo_Total")

#Restricciones de nutricionales
problema_dieta += (pan * 8 + leche * 3 + carne * 20 + vegetales * 2 >= 50, "Proteina_minima")
problema_dieta += (pan * 20 + leche * 120 + carne * 10 + vegetales * 30 >= 30, "Calcio_minimo")
problema_dieta += (pan * 2 + leche * 0.5 + carne * 3 + vegetales * 2 >= 200, "Hierro_minimo")

#Resolver el problema
problema_dieta.solve()

#Mostrar los resultados
print("="*100)
print("PROMBLEMA DE LA DIETA DE STIGLER (1945)")
print("="*100)
print(f"\nEstado de la solución: {LpStatus[problema_dieta.status]}")
print(f"\nCosto minimo diario: ${value(problema_dieta.objective):.4}")
print(f"\nCosto minimo diario: ${problema_dieta.objective.value()}")
print(f"\nCantidades óptimas (en unidades de 100g):")
print(f"\n Pan: {pan.varValue:.4} unidades ({pan.varValue * 100:.1f} g)")
print(f"\nLeche: {leche.varValue:.4} unidades ({leche.varValue * 100:.1f} g)")
print(f"\nCarne: {carne.varValue:.4} unidades ({carne.varValue * 100:.1f} g)")
print(f"\nVegetales: {vegetales.varValue:.4} unidades ({vegetales.varValue * 100:.1f} g)")

print("="*100)
print("\nAnálisis de restricciones (Valores Duales):")
print("="*100)
for nombre, restriccion in problema_dieta.constraints.items():
    print(f"\n{nombre}")
    print(f"Valor dual (precio sombra): ${restriccion.pi:.4f}")
    print(f"Holgura: {restriccion.slack:.4f}")
    print(f"\nCosto total: {problema_dieta.objective.value()}")
    print("="*100)

    #Interpretación de los resultados
    if abs(restriccion.slack) < 1e-6: #Restricción activa  
        print(f" ** Restricción ACTIVA: el nutriente está justo en su mínimo")
        print(f" ** Un aumento de 1 unidad del requerimiento incrementaria "+ f"el costo en ${restriccion.pi:.4f}")
    else: #Restricción inactiva
        print(f" ** Restricción INACTIVA: hay exceso de este nutriente")
        
#Verificación de nutrientes consumidos
print("="*100)
print("\nVerificación de nutrientes totales:")
print("="*100)
proteina_total = (pan.varValue * 8 + leche.varValue *  3 + carne.varValue * 20 + vegetales.varValue * 2)
calcio_total = (pan.varValue * 20 + leche.varValue * 120 + carne.varValue * 10 + vegetales.varValue * 30)
hierro_total = (pan.varValue * 2 + leche.varValue * 0.5 + carne.varValue * 3 + vegetales.varValue * 2)

print(f"Proteína: {proteina_total:.2f} g (requerido: 50 g)")
print(f"Calcio: {calcio_total:.2f} mg (requerido: 800 mg)")
print(f"Hierro: {hierro_total:.2f} mg (requerido: 12 mg)")