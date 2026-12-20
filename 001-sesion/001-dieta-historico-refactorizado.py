import pulp

# 1. Datos centralizados (Evita números mágicos y duplicación)
alimentos = {
    "pan":       {"costo": 0.15, "proteina": 8,  "calcio": 20,  "hierro": 2.0},
    "leche":     {"costo": 0.30, "proteina": 3,  "calcio": 120, "hierro": 0.5},
    "carne":     {"costo": 0.80, "proteina": 20, "calcio": 10,  "hierro": 3.0},
    "vegetales": {"costo": 0.20, "proteina": 2,  "calcio": 30,  "hierro": 2.0},
}

requerimientos = {
    "Proteina_minima": ("proteina", 50,  "g"),
    "Calcio_minimo":   ("calcio",   800, "mg"),
    "Hierro_minimo":   ("hierro",   12,  "mg"),
}

# 2. Definición del modelo y variables
problema = pulp.LpProblem("Problema_de_dieta", pulp.LpMinimize)
vars_alimentos = pulp.LpVariable.dicts("Unidades", alimentos.keys(), lowBound=0)

# 3. Función objetivo
problema += (
    pulp.lpSum(alimentos[a]["costo"] * vars_alimentos[a] for a in alimentos),
    "Costo_Total",
)

# 4. Restricciones nutricionales
for nombre_rest, (nutriente, minimo, _) in requerimientos.items():
    problema += (
        pulp.lpSum(alimentos[a][nutriente] * vars_alimentos[a] for a in alimentos) >= minimo,
        nombre_rest,
    )

# 5. Resolución (msg=False oculta el log técnico del solver CBC)
problema.solve(pulp.PULP_CBC_CMD(msg=False))

# 6. Reporte limpio
print("=" * 80)
print("PROBLEMA DE LA DIETA DE STIGLER (1945)")
print("=" * 80)
print(f"Estado: {pulp.LpStatus[problema.status]}")
print(f"Costo mínimo diario: ${problema.objective.value():.2f}\n")

print("Cantidades óptimas (en porciones de 100g):")
for a, var in vars_alimentos.items():
    print(f"  - {a.capitalize():<10}: {var.varValue:.4f} unidades ({var.varValue * 100:.1f} g)")

print("\n" + "=" * 80)
print("ANÁLISIS DE SENSIBILIDAD (VALORES DUALES Y HOLGURAS)")
print("=" * 80)
for nombre, rest in problema.constraints.items():
    print(f"\nRestricción: {nombre}")
    print(f"  Valor dual (precio sombra): ${rest.pi:.4f}")
    print(f"  Holgura (slack):            {rest.slack:.4f}")
    if abs(rest.slack) < 1e-6:
        print("  -> ACTIVA: El nutriente está en su límite exacto.")
        print(f"  -> Subir 1 unidad el mínimo aumentaría el costo en ${rest.pi:.4f}")
    else:
        print(f"  -> INACTIVA: Hay un exceso de {abs(rest.slack):.2f} unidades sobre el mínimo.")

print("\n" + "=" * 80)
print("VERIFICACIÓN DE NUTRIENTES TOTALES")
print("=" * 80)
for _, (nutriente, minimo, unidad) in requerimientos.items():
    total = sum(alimentos[a][nutriente] * vars_alimentos[a].varValue for a in alimentos)
    print(f"  - {nutriente.capitalize():<10}: {total:.2f} {unidad} (requerido: {minimo} {unidad})")
