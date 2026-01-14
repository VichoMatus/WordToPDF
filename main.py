from load_token import LoadToken  # Importa la clase para cargar el token
from convert_file import ConvertFile  # Importa la clase para convertir archivos
import os

# --- Cargar el token desde .env ---
print("Cargando token...")  # Mensaje informativo
loader = LoadToken()  # Crea una instancia de LoadToken

try:
    token = loader.load()  # Intenta cargar el token desde el archivo .env
    print("Token cargado exitosamente")  # Mensaje de éxito
except FileNotFoundError as e:  # Captura error si no existe .env
    print(f"Error: {e}")  # Muestra el error
    exit(1)  # Termina el programa con código de error
except ValueError as e:  # Captura error si no existe TOKEN en .env
    print(f"Error: {e}")  # Muestra el error
    exit(1)  # Termina el programa con código de error

print("\nArchivos en el directorio actual:")  # Mensaje informativo
documentos = []
for i in os.listdir():  # Muestra el listado de archivos en el directorio actual
    count = 1
    split_name = i.split('.')  # Divide el nombre del archivo por el punto para separar nombre y extensión
    if split_name[-1] == 'docx' or split_name[-1] == 'doc':
        documentos.append(split_name[0])
        count += 1
for i in range(len(documentos)):
    print(f"{i+1}. {documentos[i]}")
print("Ingrese la opcion del archivo a convertir a PDF")  # Mensaje para el usuario
try:
    opcion = int(input())  # Lee la opción ingresada por el usuario
    input_file = documentos[opcion - 1] + '.docx'
    output_file = documentos[opcion - 1] + '.pdf'
except ValueError:
    print("Opción inválida. Por favor ingrese un número.")
    exit(1)

landscape = False  # Orientación del PDF (False = vertical, True = horizontal)

# --- Realizar la conversión ---
print(f"\nConvirtiendo {input_file} a PDF...")  # Mensaje informativo
converter = ConvertFile(token)  # Crea una instancia de ConvertFile con el token

try:
    success = converter.convert_to_pdf(input_file, output_file, landscape)  # Ejecuta la conversión
    if not success:  # Si la conversión falló
        print("\n✗ La conversión no se completó correctamente")  # Mensaje de error
        exit(1)  # Termina el programa con código de error
    else:  # Si la conversión fue exitosa
        print(f"\n✓ Proceso completado! El archivo PDF está listo")  # Mensaje de éxito
except FileNotFoundError as e:  # Captura error si no existe el archivo de entrada
    print(f"\n✗ Error: {e}")  # Muestra el error
    exit(1)  # Termina el programa con código de error
