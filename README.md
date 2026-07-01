# Proyecto de Automatización de Pruebas con Python

## Propósito del proyecto

Este proyecto tiene como objetivo aplicar los conocimientos adquiridos en automatización de pruebas utilizando **Python**, **Pytest**, **Selenium WebDriver** y pruebas de **API**.

Se implementan pruebas automatizadas tanto de interfaz gráfica (**UI**) sobre el sitio de práctica **SauceDemo** (`www.saucedemo.com`) asi como pruebas de **API** utilizando el sitio **ReqRes** (`https://reqres.in`).

Durante el desarrollo del proyecto se aplican buenas prácticas de automatización y testing, tales como:

- Implementación del patrón **Page Object Model (POM)**.
- Reutilización de código mediante funciones auxiliares.
- Manejo de variables de entorno utilizando **.env**.
- Uso de **logging** para el registro y seguimiento de las ejecuciones.
- Organización y ejecución de pruebas mediante **Pytest**.
- Automatización de operaciones **CRUD** sobre APIs.

---

## Tecnologías utilizadas

- Python
- Pytest
- Selenium WebDriver
- Requests
- Pytest HTML Report
- Python Dotenv
- Logging
- Git / GitHub

---

## Funcionalidades implementadas

### Pruebas UI

Automatización del sitio de práctica SauceDemo:

- Inicio de sesión
- Validación de usuarios válidos e inválidos
- Verificación de mensajes de error
- Implementación de Page Object Model (POM)

### Pruebas API

Automatización de la API de ReqRes:

- GET
- POST
- PUT
- DELETE

---

## Estructura del proyecto

```bash
proyecto/
│
├── api/
├── data/
├── logs/
├── pages/
├── reports/
├── tests/
│   ├── api/
│   └── ui/
├── utils/
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

## Instalación de proyecto

### 1. Clonar el repositorio

```bash
git clone https://github.com/igleal/pre-entrega-automation-testing-Ignacio-Garcia.git
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

## Configuración test API

Se realizan con 'https://reqres.in/api' para hacer test a la api, para obtener una KEY de prueba entrar al sitio y registrate

En el archivo `.env.example` en la raíz del proyecto:

```env
API_KEY=
```

## Ejecutar pruebas

### Ejecutar todas las pruebas

```bash
pytest
```

### Ejecutar pruebas específicas

### Pruebas UI

```bash
pytest tests/ui
```

### Pruebas API

```bash
pytest tests/api
```
