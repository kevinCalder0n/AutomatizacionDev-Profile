# Proyecto de Pruebas Automatizadas

Este repositorio contiene pruebas automatizadas organizadas por sprint, con el objetivo de validar la calidad, funcionalidad y estabilidad del sistema.

## Estructura del proyecto

La estructura esperada del repositorio es:

.
├── selenium-tests/
├── reports/
├── utils/
├── requirements.txt
└── README.md

> Cada sprint tendrá su propio conjunto de pruebas automatizadas en la carpeta correspondiente, de modo que el proyecto se divide en 5 carpetas principales relacionadas con los 5 sprints.

## Carpetas principales

- `playwright-tests/`: reconocimiento de botones con Playwright.
- `selenium-tests/`: pruebas de navegador con Selenium y Python.
- `reports/`: reportes de ejecución, capturas de pantalla o resultados automatizados.
- `utils/`: utilidades compartidas, helpers y configuraciones comunes.

## Organización por sprint

El trabajo se dividirá en 5 sprints, por lo que cada sprint debe tener su propio conjunto de pruebas dentro de las carpetas de automatización. Dentro de cada carpeta de sprint, cada archivo Python debe representar una funcionalidad y agrupar varias pruebas relacionadas con esa funcionalidad.

Por ejemplo:

- `selenium-tests/sprint-1/`
- `selenium-tests/sprint-2/`

Esto permite mantener una estructura clara y fácil de mantener durante el desarrollo.

## Tecnologías utilizadas

- `Playwright` → reconocimiento de botones.
- `Python` → lenguaje principal para la lógica de pruebas.
- `Selenium` → automatización de pruebas en navegadores.

## Objetivos del proyecto

- Automatizar pruebas funcionales del sistema.
- Validar la interacción del usuario con la interfaz (UI).
- Detectar errores en botones, formularios y flujos críticos.

## Instalación y configuración

### 1. Instalar Playwright

```bash
npm install -D @playwright/test
npx playwright install
```

### 2. Configurar entorno Python (Selenium)

```bash
python -m venv venv1
```

Activar entorno virtual:

```powershell
cd C:\ruta\al\repositorio
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Si no existe `requirements.txt`, instala lo siguiente:

```bash
pip install selenium webdriver-manager python-dotenv
```

## Notas

- Organiza cada sprint con pruebas específicas en su carpeta para facilitar el mantenimiento.
- Dentro de cada sprint, usa un archivo Python por funcionalidad y coloca en ese archivo varias pruebas relacionadas.
- Guarda los resultados de ejecución en `reports/`.
- Coloca funciones reutilizables en `utils/`.
