# ==========================
# Sistema Experto de Diagnóstico de Autos
# ==========================

# Base de conocimiento (reglas iniciales)
reglas = [
    {
        "condiciones": {
            "arranca": "no",
            "luces": "no"
        },
        "diagnostico": "Batería descargada."
    },
    {
        "condiciones": {
            "arranca": "no",
            "luces": "si"
        },
        "diagnostico": "Fallo en el motor de arranque."
    },
    {
        "condiciones": {
            "arranca": "si",
            "se_apaga": "si"
        },
        "diagnostico": "Problema en el suministro de combustible."
    },
    {
        "condiciones": {
            "humo": "negro"
        },
        "diagnostico": "Mezcla rica de combustible."
    },
    {
        "condiciones": {
            "humo": "blanco"
        },
        "diagnostico": "Falla en la junta de culata."
    }
]

def preguntar():
    """Recoge los síntomas del usuario."""
    respuestas = {}
    respuestas["arranca"] = input("¿El auto arranca? (si/no): ").strip().lower()

    if respuestas["arranca"] == "no":
        respuestas["luces"] = input("¿Las luces del tablero encienden? (si/no): ").strip().lower()

    if respuestas["arranca"] == "si":
        respuestas["se_apaga"] = input("¿El auto se apaga al acelerar? (si/no): ").strip().lower()
        respuestas["humo"] = input("¿Qué tipo de humo sale del escape? (ninguno/negro/blanco): ").strip().lower()

    return respuestas

def inferir(respuestas):
    """Compara respuestas con las reglas y devuelve diagnóstico."""
    for regla in reglas:
        cumple = True
        for clave, valor in regla["condiciones"].items():
            if clave not in respuestas or respuestas[clave] != valor:
                cumple = False
                break
        if cumple:
            return regla["diagnostico"]
    return "No se encontró una falla en la base de conocimiento."

def sistema_experto():
    print("=== Sistema Experto: Diagnóstico de Fallas en Automóviles ===\n")
    respuestas = preguntar()
    diagnostico = inferir(respuestas)
    print("\n>>> Posible causa:", diagnostico)

# Ejecutar
if __name__ == "__main__":
    sistema_experto()
