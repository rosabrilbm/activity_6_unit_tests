"""
Pruebas del sistema de registro de usuarios.

4 pruebas que cubren:
- Registro exitoso con datos válidos
- Validación de nombre, email y contraseña

Datos de prueba:
- Usuario válido: Juan Pérez, juanp@test.com, pw@1234
"""
import pytest
from src.models import Usuario
from src.database import InMemoryDatabase
from src.user_service import UserService


class TestRegistroUsuario:
    """Pruebas de registro de usuarios."""
    
    @pytest.fixture
    def database(self):
        return InMemoryDatabase()
    
    @pytest.fixture
    def user_service(self, database):
        return UserService(database)
    
    def test_registro_exitoso_con_datos_validos(self, user_service):
        """Prueba que un usuario se pueda registrar correctamente con datos válidos."""
        # Datos de prueba
        nombre = "Juan Pérez"
        email = "juanp@test.com"
        password = "pw@1234"
        
        # Intentar registrar
        exito, mensaje, usuario = user_service.registrar_usuario(
            nombre=nombre,
            email=email,
            password=password,
            confirmar_password=password
        )
        
        # Verificar que funcionó
        assert exito == True
        assert mensaje == "Usuario registrado exitosamente"
        assert usuario is not None
        assert usuario.nombre == "Juan Pérez"
        assert usuario.email == "juanp@test.com"
        assert usuario.id is not None
        
        # Verificar que se guardó
        usuario_guardado = user_service.buscar_usuario("juanp@test.com")
        assert usuario_guardado is not None
    
    def test_nombre_invalido_rechazado(self, user_service):
        """Verifica que se rechace un nombre con números."""
        exito, mensaje, usuario = user_service.registrar_usuario(
            nombre="Juan123",
            email="juan@test.com",
            password="pass123",
            confirmar_password="pass123"
        )
        
        assert exito == False
        assert "solo puede contener letras" in mensaje.lower()
        assert usuario is None
    
    def test_email_invalido_rechazado(self, user_service):
        """Verifica que se rechace un email sin @."""
        exito, mensaje, usuario = user_service.registrar_usuario(
            nombre="María García",
            email="mariatest.com",
            password="pass123",
            confirmar_password="pass123"
        )
        
        assert exito == False
        assert "formato del correo electrónico no es válido" in mensaje.lower()
        assert usuario is None
    
    def test_password_invalida_rechazada(self, user_service):
        """Verifica que se rechace una contraseña muy corta."""
        exito, mensaje, usuario = user_service.registrar_usuario(
            nombre="Pedro López",
            email="pedro@test.com",
            password="ab1",
            confirmar_password="ab1"
        )
        
        assert exito == False
        assert "al menos 6 caracteres" in mensaje.lower()
        assert usuario is None
