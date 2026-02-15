"""
Módulo de servicio de registro de usuarios.
Contiene la lógica de negocio para el registro de usuarios.
"""
import re
from typing import Dict, Tuple
from src.models import Usuario
from src.database import InMemoryDatabase


class RegistroException(Exception):
    """Excepción personalizada para errores de registro."""
    pass


class UserService:
    """
    Servicio de registro y gestión de usuarios.
    
    Implementa las reglas de negocio para el registro de usuarios según
    el caso de uso especificado.
    """
    
    def __init__(self, database: InMemoryDatabase):
        """
        Inicializa el servicio con una base de datos.
        
        Args:
            database: Instancia de la base de datos a utilizar
        """
        self.db = database
    
    def registrar_usuario(self, nombre: str, email: str, password: str, 
                         confirmar_password: str) -> Tuple[bool, str, Usuario]:
        """
        Registra un nuevo usuario en el sistema.
        
        Este método implementa el flujo completo del caso de uso de registro:
        1. Valida el nombre
        2. Valida el correo electrónico
        3. Valida la contraseña
        4. Confirma que las contraseñas coincidan
        5. Verifica que el usuario no exista previamente
        6. Crea y guarda el usuario
        
        Args:
            nombre: Nombre completo del usuario
            email: Correo electrónico del usuario
            password: Contraseña del usuario
            confirmar_password: Confirmación de la contraseña
            
        Returns:
            Tupla (éxito, mensaje, usuario)
            - éxito: True si se registró correctamente, False en caso contrario
            - mensaje: Mensaje descriptivo del resultado
            - usuario: El usuario registrado o None si hubo error
        """
        # Paso 1: Validar nombre
        validacion_nombre = self._validar_nombre(nombre)
        if not validacion_nombre["valido"]:
            return False, validacion_nombre["mensaje"], None
        
        # Paso 2: Validar correo electrónico
        validacion_email = self._validar_email(email)
        if not validacion_email["valido"]:
            return False, validacion_email["mensaje"], None
        
        # Paso 3: Validar contraseña
        validacion_password = self._validar_password(password)
        if not validacion_password["valido"]:
            return False, validacion_password["mensaje"], None
        
        # Paso 4: Confirmar contraseña
        if password != confirmar_password:
            return False, "Las contraseñas no coinciden", None
        
        # Paso 5: Verificar que el usuario no exista
        usuario_existente = self.db.buscar_por_email(email)
        if usuario_existente:
            return False, "El usuario ya está registrado con este correo electrónico", None
        
        # Paso 6: Crear y guardar usuario
        nuevo_usuario = Usuario(
            nombre=nombre.strip(),
            email=email.strip().lower(),
            password=password  # En producción debería estar hasheada
        )
        
        usuario_guardado = self.db.guardar_usuario(nuevo_usuario)
        
        return True, "Usuario registrado exitosamente", usuario_guardado
    
    def _validar_nombre(self, nombre: str) -> Dict[str, any]:
        """
        Valida que el nombre sea válido.
        
        Reglas:
        - No debe estar vacío
        - Debe tener al menos 2 caracteres
        - Solo debe contener letras y espacios
        
        Args:
            nombre: Nombre a validar
            
        Returns:
            Diccionario con 'valido' (bool) y 'mensaje' (str)
        """
        if not nombre or not nombre.strip():
            return {"valido": False, "mensaje": "El nombre no puede estar vacío"}
        
        nombre = nombre.strip()
        
        if len(nombre) < 2:
            return {"valido": False, "mensaje": "El nombre debe tener al menos 2 caracteres"}
        
        if not re.match(r"^[a-záéíóúñA-ZÁÉÍÓÚÑ\s]+$", nombre):
            return {"valido": False, "mensaje": "El nombre solo puede contener letras y espacios"}
        
        return {"valido": True, "mensaje": "Nombre válido"}
    
    def _validar_email(self, email: str) -> Dict[str, any]:
        """
        Valida que el correo electrónico tenga formato válido.
        
        Reglas:
        - No debe estar vacío
        - Debe tener formato de email válido (contener @ y dominio)
        
        Args:
            email: Correo electrónico a validar
            
        Returns:
            Diccionario con 'valido' (bool) y 'mensaje' (str)
        """
        if not email or not email.strip():
            return {"valido": False, "mensaje": "El correo electrónico no puede estar vacío"}
        
        email = email.strip()
        
        # Patrón simple de validación de email
        patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron_email, email):
            return {"valido": False, "mensaje": "El formato del correo electrónico no es válido"}
        
        return {"valido": True, "mensaje": "Email válido"}
    
    def _validar_password(self, password: str) -> Dict[str, any]:
        """
        Valida que la contraseña cumpla con los requisitos de seguridad.
        
        Reglas:
        - No debe estar vacía
        - Debe tener al menos 6 caracteres
        - Debe contener al menos una letra
        - Debe contener al menos un número o carácter especial
        
        Args:
            password: Contraseña a validar
            
        Returns:
            Diccionario con 'valido' (bool) y 'mensaje' (str)
        """
        if not password:
            return {"valido": False, "mensaje": "La contraseña no puede estar vacía"}
        
        if len(password) < 6:
            return {"valido": False, "mensaje": "La contraseña debe tener al menos 6 caracteres"}
        
        # Debe contener al menos una letra
        if not re.search(r'[a-zA-Z]', password):
            return {"valido": False, "mensaje": "La contraseña debe contener al menos una letra"}
        
        # Debe contener al menos un número o carácter especial
        if not re.search(r'[0-9@#$%^&+=!]', password):
            return {"valido": False, 
                   "mensaje": "La contraseña debe contener al menos un número o carácter especial"}
        
        return {"valido": True, "mensaje": "Contraseña válida"}
    
    def buscar_usuario(self, email: str) -> Usuario:
        """
        Busca un usuario por su correo electrónico.
        
        Args:
            email: Correo electrónico del usuario
            
        Returns:
            El usuario si existe, None en caso contrario
        """
        return self.db.buscar_por_email(email)
    
    def obtener_todos_usuarios(self):
        """
        Obtiene todos los usuarios registrados.
        
        Returns:
            Lista de todos los usuarios
        """
        return self.db.obtener_todos()
