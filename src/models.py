"""
Módulo de modelos del sistema.
Contiene la definición de la clase Usuario.
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Usuario:
    """
    Modelo de Usuario del sistema.
    
    Atributos:
        id: Identificador único del usuario (opcional, se asigna al guardar)
        nombre: Nombre completo del usuario
        email: Correo electrónico del usuario
        password: Contraseña del usuario (en un sistema real debería estar hasheada)
        fecha_registro: Fecha y hora de registro del usuario
    """
    nombre: str
    email: str
    password: str
    id: Optional[int] = None
    fecha_registro: Optional[datetime] = None
    
    def __post_init__(self):
        """Inicializa la fecha de registro si no está establecida."""
        if self.fecha_registro is None:
            self.fecha_registro = datetime.now()
    
    def __repr__(self):
        return f"Usuario(id={self.id}, nombre='{self.nombre}', email='{self.email}')"
