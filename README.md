# Sistema de Registro de Usuarios - Pruebas Unitarias

Proyecto de pruebas unitarias para validar el registro de usuarios con base de datos en memoria usando Python y pytest.

## Descripción

Sistema que permite registrar usuarios validando sus datos. Incluye 4 pruebas unitarias que cubren 2 casos de uso: registro exitoso y validación de datos inválidos.

## Casos de Uso

### Caso 1: Registro Exitoso
Usuario se registra con información válida. El sistema valida los datos, crea el usuario y muestra confirmación.

**Datos de prueba:** Juan Pérez, juanp@test.com, pw@1234

### Caso 2: Validación de Datos
El sistema rechaza datos inválidos según estas reglas:

**Nombre:**
- Mínimo 2 caracteres, solo letras y espacios

**Email:**
- Formato válido con @ y dominio

**Contraseña:**
- Mínimo 6 caracteres, al menos 1 letra y 1 número/símbolo
- Las contraseñas deben coincidir
- Email debe ser único

## Estructura del Proyecto

```
QA/
├── src/
│   ├── models.py              # Modelo Usuario
│   ├── database.py            # Base de datos en memoria
│   └── user_service.py        # Lógica de registro y validación
├── tests/
│   └── test_user_registration.py  # 4 pruebas unitarias
├── requirements.txt
└── README.md
```

## Pruebas Implementadas

| # | Nombre | Caso | Descripción |
|---|--------|------|-------------|
| 1 | test_registro_exitoso_con_datos_validos | CASO 1 | Registro exitoso con datos válidos |
| 2 | test_nombre_invalido_rechazado | CASO 2 | Rechaza nombre con números (Juan123) |
| 3 | test_email_invalido_rechazado | CASO 2 | Rechaza email sin @ (mariatest.com) |
| 4 | test_password_invalida_rechazada | CASO 2 | Rechaza contraseña corta (ab1) |

### Detalle de Pruebas

**1. test_registro_exitoso_con_datos_validos**
- Propósito: Validar registro correcto con datos válidos
- Verifica: retorna éxito=True, confirmación, usuario creado, guardado en BD

**2. test_nombre_invalido_rechazado**
- Propósito: Rechazar nombre con números
- Entrada: Juan123 (inválido)
- Verifica: éxito=False, mensaje "solo puede contener letras", usuario no creado

**3. test_email_invalido_rechazado**
- Propósito: Rechazar email sin formato válido
- Entrada: mariatest.com (sin @)
- Verifica: éxito=False, mensaje "formato del correo no es válido", usuario no creado

**4. test_password_invalida_rechazada**
- Propósito: Rechazar contraseña muy corta
- Entrada: ab1 (3 caracteres)
- Verifica: éxito=False, mensaje "al menos 6 caracteres", usuario no creado

## Instalación

```bash
pip install -r requirements.txt
```

Dependencias: pytest >= 7.0.0, pytest-cov >= 4.0.0

## Ejecución

**Ejecutar pruebas:**
```bash
python -m pytest tests/ -v
```

**Ver cobertura:**
```bash
python -m pytest tests/ --cov=src --cov-report=term-missing
```

## Resultados

✅ 4/4 pruebas pasando (100%)  
✅ 90% cobertura de código  
✅ 2 casos de uso cubiertos
