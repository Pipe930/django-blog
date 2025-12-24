from sys import path
import platform
import argparse

system = platform.system()
path_relative = path[0].split("\\")
path.pop()
ruta = "\\".join(path_relative).replace("scripts", "")
path_settings = ""

if system == "Windows":
    path_settings = "core\\settings.py"
elif system == "Linux" or system == "Darwin":
    path_settings = "core/settings.py"
else:
    print(f"Sistema no reconocido: {system}")

def get_args():
    parser = argparse.ArgumentParser(
        description="Selecciona el motor de base de datos para Django"
    )

    parser.add_argument(
        "-db", "--database",
        choices=["sqlite", "mysql", "postgresql"],
        required=True,
        help="Motor de base de datos a utilizar"
    )

    return parser.parse_args()

def main():
    while True:

        args = get_args()
        type_database = args.database

        with open(ruta + path_settings, "r") as archivo:
            lines = archivo.readlines()

        for i, linea in enumerate(lines):
            if "DATABASES" in linea:
                indice = i
                break
        try:
            if type_database == "sqlite":
                lines[indice] = f"DATABASES = {'SQLITE'}\n"
                break

            elif type_database == "mysql":
                lines[indice] = f"DATABASES = {'MYSQL'}\n"
                break

            elif type_database == "postgresql":
                lines[indice] = f"DATABASES = {'POSTGRESQL'}\n"
                break

            else:
                print("Tiene que seleccionar una opcion 'sqlite', 'mysql' o 'postgresql'")
        except IndexError:
            print("No se a encontrado la palabra 'DATABASES'")

    with open(ruta + path_settings, "w") as archivo:
        archivo.writelines(lines)

if __name__ == "__main__":
    main()