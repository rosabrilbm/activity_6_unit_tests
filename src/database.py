"""
Módulo de base de datos en memoria.
Simula una base de datos utilizando diccionarios en memoria.
"""
from typing import Dict, Optional, List
from src.models import Usuario


class InMemoryDatabase:
    """
    Base de datos en memoria para almacenar usuarios.
    
    Simula una base de datos real utilizando estructuras de datos en memoria.
    """
    
    def __init__(self):
        """Inicializa la base de datos vacía."""
        self._usuarios: Dict[int, Usuario] = {}
        self._email_index: Dict[str, int] = {}  # Índice para búsqueda rápida por email
        self._next_id: int = 1
    
    def guardar_usuario(self, usuario: Usuario) -> Usuario:
        """
        Guarda un usuario en la base de datos.
        
        Args:
            usuario: El usuario a guardar
            
        Returns:
            El usuario guardado con su ID asignado
        """
        # Asignar ID si no tiene
        if usuario.id is None:
            usuario.id = self._next_id
            self._next_id += 1
        
        # Guardar usuario
        self._usuarios[usuario.id] = usuario
        self._email_index[usuario.email.lower()] = usuario.id
        
        return usuario
    
    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        """
        Busca un usuario por su correo electrónico.
        
        Args:
            email: Correo electrónico del usuario
            
        Returns:
            El usuario si existe, None en caso contrario
        """
        user_id = self._email_index.get(email.lower())
        if user_id is not None:
            return self._usuarios.get(user_id)
        return None
    
    def buscar_por_id(self, user_id: int) -> Optional[Usuario]:
        """
        Busca un usuario por su ID.
        
        Args:
            user_id: ID del usuario
            
        Returns:
            El usuario si existe, None en caso contrario
        """
        return self._usuarios.get(user_id)
    
    def obtener_todos(self) -> List[Usuario]:
        """
        Obtiene todos los usuarios de la base de datos.
        
        Returns:
            Lista de todos los usuarios
        """
        return list(self._usuarios.values())
    
    def eliminar_usuario(self, user_id: int) -> bool:
        """
        Elimina un usuario de la base de datos.
        
        Args:
            user_id: ID del usuario a eliminar
            
        Returns:
            True si se eliminó, False si no existía
        """
        usuario = self._usuarios.get(user_id)
        if usuario:
            del self._usuarios[user_id]
            del self._email_index[usuario.email.lower()]
            return True
        return False
    
    def limpiar(self):
        """Limpia toda la base de datos."""
        self._usuarios.clear()
        self._email_index.clear()
        self._next_id = 1
    
    def contar_usuarios(self) -> int:
        """
        Cuenta el número total de usuarios.
        
        Returns:
            Número de usuarios en la base de datos
        """
        return len(self._usuarios)
