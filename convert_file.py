import os  # Para operaciones de archivos y rutas
import urllib.request  # Para hacer peticiones HTTP
import urllib.error  # Para manejar errores HTTP
import urllib.parse  # Para codificar URLs
import uuid  # Para generar identificadores únicos

# Clase para convertir archivos usando la API de ApyHub
class ConvertFile: 
    def __init__(self, token):
        self.token = token  # Guarda el token de autenticación como atributo de instancia
        self.api_url = "https://api.apyhub.com/convert/word-file/pdf-file"  # URL base de la API de conversión
    
    def convert_to_pdf(self, input_file, output_file='output.pdf', landscape=False):
        # Verifica que el archivo de entrada existe
        if not os.path.exists(input_file):  # Comprueba si la ruta del archivo existe en el sistema
            raise FileNotFoundError(f"El archivo {input_file} no existe")  # Lanza excepción si no existe
        
        # Construye la URL con los parámetros codificados
        output_encoded = urllib.parse.quote(output_file)  # Codifica el nombre del archivo de salida para la URL
        url = f"{self.api_url}?output={output_encoded}&landscape={str(landscape).lower()}"  # Añade parámetros query string
        
        # Genera un boundary único para el multipart/form-data
        boundary = uuid.uuid4().hex  # Crea un identificador hexadecimal único para separar las partes del formulario
        
        # Configura los headers de la petición
        headers = {
            "apy-token": self.token,  # Token de autenticación en el header
            "Content-Type": f"multipart/form-data; boundary={boundary}"  # Tipo de contenido con el boundary
        }
        
        # Lee el contenido del archivo
        with open(input_file, 'rb') as f:  # Abre el archivo en modo binario de lectura
            file_content = f.read()  # Lee todo el contenido del archivo en bytes
        
        # Construye el body en formato multipart/form-data
        data = []  # Inicializa una lista vacía para almacenar cada parte del cuerpo
        data.append(f'--{boundary}'.encode('utf-8'))  # Añade la línea de inicio del boundary convertida a bytes
        data.append(f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(input_file)}"'.encode('utf-8'))  # Header con el nombre del campo y archivo
        data.append(b'Content-Type: application/vnd.openxmlformats-officedocument.wordprocessingml.document')  # Header con el tipo MIME del archivo Word
        data.append(b'')  # Línea vacía entre headers y contenido (requerido por el protocolo)
        data.append(file_content)  # Añade el contenido binario del archivo
        data.append(f'--{boundary}--'.encode('utf-8'))  # Añade la línea de cierre del boundary (con dos guiones al final)
        data.append(b'')  # Línea vacía final
        
        # Junta todas las partes con saltos de línea CRLF (\r\n)
        body = b'\r\n'.join(data)  # Une todos los elementos de la lista con el separador de línea estándar HTTP
        
        # Crea la petición HTTP POST
        req = urllib.request.Request(url, data=body, headers=headers, method='POST')  # Construye el objeto Request con URL, body, headers y método
        
        try:  # Inicia el bloque para capturar excepciones
            # Envía la petición y procesa la respuesta
            with urllib.request.urlopen(req) as response:  # Abre la conexión HTTP y envía la petición
                if response.status == 200:  # Verifica si el código de estado HTTP es 200 (éxito)
                    # Guarda el PDF generado
                    with open(output_file, 'wb') as f:  # Abre/crea el archivo de salida en modo escritura binaria
                        f.write(response.read())  # Lee la respuesta (el PDF) y lo escribe en el archivo
                    print(f"Conversión exitosa! PDF guardado en {output_file}")  # Mensaje de confirmación
                    return True  # Retorna True indicando éxito
                else:  # Si el código de estado no es 200
                    print(f"La petición falló con código {response.status}")  # Muestra el código de estado
                    print(response.read().decode('utf-8'))  # Muestra el cuerpo de la respuesta decodificado
                    return False  # Retorna False indicando fallo
        except urllib.error.HTTPError as e:  # Captura errores HTTP específicos (4xx, 5xx)
            print(f"Error HTTP {e.code}: {e.reason}")  # Muestra código y razón del error
            print(e.read().decode('utf-8'))  # Muestra detalles adicionales del error del servidor
            return False  # Retorna False indicando fallo
        except urllib.error.URLError as e:  # Captura errores de URL/conexión
            print(f"Error de URL: {e.reason}")  # Muestra la razón del error de conexión
            return False  # Retorna False indicando fallo
