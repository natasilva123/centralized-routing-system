# Sistema de Enrutamiento Centralizado

Este proyecto es un sistema de enrutamiento centralizado desarrollado en Python para la asignatura Informática para Telecomunicaciones.

El sistema simula una arquitectura basada en controlador, donde las aplicaciones de routers envían información a un controlador central. El controlador valida los mensajes recibidos, almacena la topología de red y prepara la estructura necesaria para calcular rutas en los siguientes sprints.

## Alcance del Sprint 1

La versión actual corresponde al Sprint 1 del proyecto.

Funcionalidades implementadas:

- Validación del mensaje de registro de router.
- Validación del mensaje de actualización de topología.
- Definición del formato JSON para información de vecinos.
- Almacenamiento de la topología mediante lista de adyacencia.
- Persistencia de la topología en un archivo JSON.
- Pruebas básicas con mensajes válidos e inválidos.

## Requisitos cubiertos

Esta implementación del Sprint 1 apoya los siguientes requisitos:

- **FR-01:** Registro de routers.
- **FR-02:** Intercambio de información de vecinos.
- **FR-03:** Almacenamiento de la topología.
- **FR-10:** Validación de mensajes entrantes.

## Estructura del proyecto

```text
app/
├── controllers/
├── dao/
│   └── topology_dao.py
├── data/
│   └── topology.json
├── models/
│   ├── link.py
│   ├── router.py
│   └── topology.py
├── network/
├── services/
│   ├── message_service.py
│   └── topology_service.py
├── utils/
│   └── constants.py
├── views/
└── main.py

tests/
└── test_validation.py
```

## Componentes principales

### MessageService

Se encarga de validar los mensajes que llegan al controlador antes de procesarlos.

Valida aspectos como:

- Tipo de mensaje.
- Campos obligatorios.
- Identificador del router.
- Formato de dirección IP.
- Puerto válido.
- Formato de la lista de vecinos.
- Costos numéricos y no negativos.

### TopologyService

Procesa los mensajes válidos y actualiza la topología de red.

La topología se representa mediante una lista de adyacencia:

```python
{
    "R1": {"R2": 10, "R3": 5},
    "R2": {"R1": 10, "R4": 2},
    "R3": {"R1": 5, "R4": 8},
    "R4": {"R2": 2, "R3": 8}
}
```

### TopologyDAO

Se encarga de guardar la topología actual en un archivo JSON ubicado en:

```text
app/data/topology.json
```

## Ejemplos de mensajes JSON

### REGISTER_ROUTER

```json
{
  "type": "REGISTER_ROUTER",
  "router_id": "R1",
  "ip": "127.0.0.1",
  "port": 5001
}
```

### TOPOLOGY_UPDATE

```json
{
  "type": "TOPOLOGY_UPDATE",
  "router_id": "R1",
  "neighbors": [
    {
      "neighbor_id": "R2",
      "cost": 10
    },
    {
      "neighbor_id": "R3",
      "cost": 5
    }
  ]
}
```

## Cómo ejecutar el proyecto

Desde la carpeta raíz del proyecto, ejecutar:

```bash
python -m app.main
```

Este comando valida mensajes de ejemplo, construye la topología, la muestra en consola y la guarda en formato JSON.

## Cómo ejecutar las pruebas de validación

Desde la carpeta raíz del proyecto, ejecutar:

```bash
python -m tests.test_validation
```

El archivo de pruebas incluye mensajes válidos e inválidos para verificar que el controlador acepte datos correctos y rechace datos incorrectos.

## Enfoque de almacenamiento

En el Sprint 1 no se usa una base de datos relacional.

La topología se almacena de dos formas:

1. En memoria, usando diccionarios de Python.
2. En un archivo JSON, como evidencia de persistencia.

Este enfoque es suficiente para el alcance educativo del Sprint 1, ya que el objetivo principal es validar mensajes y construir la topología inicial de la red.

## Contribución en Sprint 1

En este Sprint 1 se trabajó principalmente en:

- Formato JSON para actualización de topología.
- Validación de mensajes entrantes.
- Soporte para la estructura de topología.
- Pruebas de validación.
- Persistencia básica en archivo JSON.
