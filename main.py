def saludar(nombre: str) -> str:
    return f"Hola, {nombre}. Bienvenido a DevOps UNIR."

def despedir(nombre: str) -> str:
    return f"Hasta luego, {nombre}. Practica completada."

if __name__ == "__main__":
    print(saludar("José Luis"))
    print(despedir("José Luis"))
