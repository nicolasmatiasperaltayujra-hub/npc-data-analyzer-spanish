import numpy as np

VIDA_BAJA = 25
HAMBRE_ALTA = 75

datos_npcs = {
    "nombre": ["Juan", "María", "Pedro", "Ana", "Luis"],
    "vida": [20, 30, 15, 40, 10],
    "hambre": [80, 60, 90, 50, 70],
    "ataque": [50, 70, 30, 60, 40],
    "accion_elegida": ["descansar", "atacar", "descansar", "atacar", "descansar"],
}


def clasificar_accion(vida, hambre, ataque):
  if vida < VIDA_BAJA:
    return "descansar"
  elif hambre > HAMBRE_ALTA:
    return "buscar comida"
  elif ataque > 50:
    return "atacar"
  else:
    return "huir"


def calcular_dano_estimado(vida, hambre, ataque):
  factor_hambre = 0.7 if hambre > HAMBRE_ALTA else 1.0
  factor_vida = 0.8 if vida < VIDA_BAJA else 1.0
  return round(ataque * factor_hambre * factor_vida, 1)


def promedios_npcs(datos):
  vida_prom = np.mean(datos["vida"])
  hambre_prom = np.mean(datos["hambre"])
  ataque_prom = np.mean(datos["ataque"])
  return vida_prom, hambre_prom, ataque_prom


while True:
  pregunta = input("¿Desea ingresar un nuevo NPC? (s/n): ").strip().lower()

  if pregunta == "s":
    try:
      nombre_npc = input("Ingrese el nombre del NPC: ").strip()
      vida_npc = int(input("Ingrese la vida del NPC: "))
      hambre_npc = int(input("Ingrese el hambre del NPC: "))
      ataque_npc = int(input("Ingrese el ataque del NPC: "))

      accion_npc = clasificar_accion(vida_npc, hambre_npc, ataque_npc)

      datos_npcs["nombre"].append(nombre_npc)
      datos_npcs["vida"].append(vida_npc)
      datos_npcs["hambre"].append(hambre_npc)
      datos_npcs["ataque"].append(ataque_npc)
      datos_npcs["accion_elegida"].append(accion_npc)
      print(f"NPC '{nombre_npc}' agregado con acción: {accion_npc}\n")

    except ValueError:
      print("Por favor, ingrese números enteros válidos para vida, hambre y ataque.\n")

  elif pregunta == "n":
    break

  else:
    print("Por favor, ingrese 's' o 'n'.\n")

vida_prom, hambre_prom, ataque_prom = promedios_npcs(datos_npcs)

lineas_reporte = ["Lista de NPCs:"]
for i in range(len(datos_npcs["nombre"])):
  dano_est = calcular_dano_estimado(
      datos_npcs["vida"][i], datos_npcs["hambre"][i], datos_npcs["ataque"][i]
  )
  linea = (
      f"Nombre: {datos_npcs['nombre'][i]}, "
      f"Vida: {datos_npcs['vida'][i]}, "
      f"Hambre: {datos_npcs['hambre'][i]}, "
      f"Ataque: {datos_npcs['ataque'][i]}, "
      f"Acción: {datos_npcs['accion_elegida'][i]}, "
      f"Daño estimado: {dano_est}"
  )
  lineas_reporte.append(linea)

lineas_reporte.append(
    f"\nPromedios -> Vida: {vida_prom:.1f}, Hambre: {hambre_prom:.1f}, Ataque: {ataque_prom:.1f}"
)

for linea in lineas_reporte:
  print(linea)

try:
  with open("npcs.txt", "w", encoding="utf-8") as f:
    for linea in lineas_reporte:
      f.write(linea + "\n")
  print("\nReporte guardado en 'npcs.txt'.")
except Exception as e:
  print(f"Error al escribir en el archivo: {e}")