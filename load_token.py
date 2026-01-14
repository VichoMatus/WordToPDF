import os

#Clase para cargar el token desde un archivo .env
class LoadToken:
    def __init__(self):

        self.token = None #almacenará el valor del token una vez cargado
        self.env_path = os.path.join(os.path.dirname(__file__), '.env') #construye la ruta completa al archivo .env en el mismo directorio que este script
    
    def load(self):
        # Verifica si el archivo .env existe en la ruta especificada
        if not os.path.exists(self.env_path):
            raise FileNotFoundError(f".env no encontrado en {self.env_path}")
        
        # Abre el archivo .env en modo lectura
        with open(self.env_path, 'r') as file:
            # Itera línea por línea en el archivo
            for line in file:
                # Busca la línea que comienza con 'token='
                if line.startswith('token='):
                    # Extrae el valor después del '=' eliminando espacios en blanco
                    # split('=', 1) divide la línea en máximo 2 partes por el primer '='
                    self.token = line.strip().split('=', 1)[1]
                    break  # Sale del bucle una vez encontrado el token
        
        # Verifica que se haya encontrado el token
        if self.token is None:
            raise ValueError("token no encontrado en el archivo .env")
        
        # Retorna el valor del token
        return self.token