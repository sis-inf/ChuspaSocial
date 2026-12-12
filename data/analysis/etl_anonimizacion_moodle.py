
import argparse
import csv
import hashlib
import hmac
import os
from pathlib import Path


# Columnas que contienen información personal o texto privado.
COLUMNAS_PII = {
    "email",
    "username",
    "fullname",
    "first_name",
    "firstname",
    "last_name",
    "lastname",
    "private_text",
    "privatetext",
    "private_message",
    "privatemessage",
    "private_content",
    "private_message_text",
    "texto_privado",
    "mensaje_privado",
    "phone1",
    "phone2",
    "address",
}


def normalizar_nombre(nombre):
    """Normaliza un encabezado para comparar nombres de columnas."""
    return nombre.strip().lower().replace(" ", "_").replace("-", "_")


def anonimizar_identificador(identificador, salt):
    """Genera un identificador anónimo usando HMAC-SHA256."""
    return hmac.new(
        salt,
        identificador.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


def procesar_csv(ruta_entrada, ruta_salida, columna_id, salt):
    """Anonimiza identificadores y elimina columnas PII del CSV."""

    ruta_entrada = Path(ruta_entrada)
    ruta_salida = Path(ruta_salida)

    if not ruta_entrada.is_file():
        raise FileNotFoundError(
            f"No se encontró el archivo de entrada: {ruta_entrada}"
        )

    if ruta_entrada.resolve() == ruta_salida.resolve():
        raise ValueError("El archivo de entrada y salida deben ser diferentes.")

    filas_procesadas = 0

    with ruta_entrada.open(
        "r", encoding="utf-8-sig", newline=""
    ) as archivo_entrada:

        lector = csv.DictReader(archivo_entrada)

        if not lector.fieldnames:
            raise ValueError("El CSV no contiene encabezados.")

        if any(not nombre or not nombre.strip() for nombre in lector.fieldnames):
            raise ValueError("El CSV contiene encabezados vacíos.")

        if len(lector.fieldnames) != len(set(lector.fieldnames)):
            raise ValueError("El CSV contiene encabezados duplicados.")

        # Comprobar que existe la columna identificadora.
        if columna_id not in lector.fieldnames:
            raise ValueError(
                f"No existe la columna identificadora '{columna_id}'. "
                f"Columnas disponibles: {lector.fieldnames}"
            )

        # Identificar las columnas que deben eliminarse.
        columnas_eliminadas = [
            nombre
            for nombre in lector.fieldnames
            if normalizar_nombre(nombre) in COLUMNAS_PII
        ]

        if columna_id in columnas_eliminadas:
            raise ValueError(
                "La columna identificadora no puede ser eliminada como PII."
            )

        columnas_salida = [
            nombre
            for nombre in lector.fieldnames
            if nombre not in columnas_eliminadas
        ]

        # Comprobar que la columna identificadora permanece en la salida.
        if columna_id not in columnas_salida:
            raise ValueError("La columna identificadora no está en la salida.")

        with ruta_salida.open(
            "w", encoding="utf-8", newline=""
        ) as archivo_salida:

            escritor = csv.DictWriter(
                archivo_salida,
                fieldnames=columnas_salida,
                extrasaction="raise"
            )

            escritor.writeheader()

            for numero_fila, fila in enumerate(lector, start=2):

                if None in fila:
                    raise ValueError(
                        f"La fila {numero_fila} contiene más valores "
                        "que columnas."
                    )

                identificador = fila.get(columna_id)

                if identificador is None or not identificador.strip():
                    raise ValueError(
                        f"La fila {numero_fila} tiene un identificador vacío."
                    )

                # Reemplazar el identificador original por su hash.
                fila[columna_id] = anonimizar_identificador(
                    identificador,
                    salt
                )

                # Eliminar las columnas con información personal.
                for columna in columnas_eliminadas:
                    fila.pop(columna, None)

                escritor.writerow(fila)
                filas_procesadas += 1

    # Validar el archivo CSV generado.
    with ruta_salida.open(
        "r", encoding="utf-8", newline=""
    ) as archivo_validacion:

        lector_validacion = csv.DictReader(archivo_validacion)

        encabezados_salida = lector_validacion.fieldnames or []

        if columna_id not in encabezados_salida:
            raise ValueError(
                "Validación fallida: no se encuentra el identificador."
            )

        columnas_pii_restantes = [
            nombre
            for nombre in encabezados_salida
            if normalizar_nombre(nombre) in COLUMNAS_PII
        ]

        if columnas_pii_restantes:
            raise ValueError(
                "Validación fallida: permanecen columnas PII: "
                + ", ".join(columnas_pii_restantes)
            )

        filas_salida = sum(1 for _ in lector_validacion)

        if filas_salida != filas_procesadas:
            raise ValueError(
                "Validación fallida: la cantidad de filas no coincide."
            )

    print("Proceso de anonimización completado.")
    print(f"Filas procesadas: {filas_procesadas}")
    print(
        "Columnas eliminadas: "
        + (", ".join(columnas_eliminadas) if columnas_eliminadas else "Ninguna")
    )
    print(f"Archivo generado: {ruta_salida}")


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Pipeline ETL para anonimizar datos Moodle "
            "y preparar archivos CSV para analítica."
        )
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Ruta del archivo CSV de entrada."
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Ruta del archivo CSV anonimizado de salida."
    )

    parser.add_argument(
        "--user-id-column",
        required=True,
        help="Nombre exacto de la columna que contiene el identificador de usuario."
    )

    parser.add_argument(
        "--salt-env",
        default="MOODLE_ETL_SALT",
        help="Nombre de la variable de entorno que contiene la sal."
    )

    args = parser.parse_args()

    valor_salt = os.environ.get(args.salt_env)

    if not valor_salt:
        parser.error(
            f"La variable de entorno '{args.salt_env}' no está definida "
            "o está vacía."
        )

    try:
        procesar_csv(
            args.input,
            args.output,
            args.user_id_column,
            valor_salt.encode("utf-8")
        )
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
