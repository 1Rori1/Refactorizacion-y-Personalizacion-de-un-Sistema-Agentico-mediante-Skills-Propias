# Refactorización y Personalización de un Sistema Agéntico mediante Skills Propias

## Sistema Arquitectónico Multi-Agente: Mapeo de Ocio Nocturno (MVP)

Este repositorio contiene la arquitectura refactorizada y modularizada para el procesamiento inteligente de intenciones de usuario orientadas al descubrimiento de locales y zonas de entretenimiento dentro del MVP de vida nocturna. 

El núcleo del desarrollo se centra en la erradicación de lógicas monolíticas, aislando por completo los algoritmos de búsqueda, la ingesta de archivos de entrada y las configuraciones funcionales en entidades de software autónomas y reutilizables.

---

## 1. Patrones de Diseño Implementados

*   **Pattern Strategy (Estrategia):** Encapsulado directamente en `skills.py` mediante la clase `SearchNightlifeSkill`. Permite que la lógica de búsqueda y filtrado de datos funcione de forma independiente de la interfaz conversacional, haciendo viable mutar o sustituir el algoritmo o el origen de datos sin alterar al agente.
*   **Template Method (Método Plantilla):** Codificado en la clase abstracta `BaseAgentTemplate` (`agent.py`). Define el esqueleto del ciclo de vida del agente (inicialización de propiedades, configuración estructural de logs y registro estricto de herramientas), delegando la ejecución del flujo de interacción final (`handle_interaction`) a las subclases especializadas.
*   **Inyección de Dependencias:** El set de datos del MVP se desacopla por completo del código del agente. Los registros son leídos externamente e inyectados dinámicamente desde `main.py` hacia las habilidades en su fase de instanciación.

---

## 2. Mapa Arquitectónico del Directorio

```text
proyecto-refactorizacion/
├── zonas_mvp.json          # Archivo de entrada con el set de datos estructurado del MVP (JSON).
├── skills.py               # Habilidades atómicas encapsuladas (Carga de datos de entrada e I/O, Filtrado puro).
├── agent.py                # Abstracción base del ciclo de vida (Templates) e implementación personalizada del agente.
├── main.py                 # Orquestador principal, inicialización de componentes e inyección de dependencias.
└── README.md               # Documentación técnica del sistema, patrones aplicados y manual de entrega.
```
## 3. Especificación Técnica de Agentes (Agents Templates)
A continuación se detalla el contrato operacional y los metadatos de la habilidad inyectada en el sistema para la interpretación contextual de las solicitudes de los usuarios:

```text
name: find-nightlife-zones
description: Skill diseñada para interpretar preferencias de ocio nocturno y consultar el catálogo de recintos disponibles en el MVP (bares, discotecas, zonas seguras). Se acciona cuando el contexto de la conversación implica salidas, fiestas o recomendaciones de lugares para socializar.
version: 1.0.0
domain: Lifestyle & Entertainment MVP
dependencies:
  - python3
```
## Propósito del Módulo
Este componente dota al agente de la capacidad para procesar criterios de vida nocturna (ambiente, tipo de local) y realizar cruces de información contra el directorio de establecimientos. El objetivo principal es aislar la lógica de obtención de datos del modelo de lenguaje, evitando alucinaciones en las recomendaciones.

## Restricciones y Alcance (Guardrails)
Operación Válida: Consultas de lectura sobre la matriz de zonas mapeadas. Filtrado mediante coincidencia de texto (string matching).

## Bloqueos de Seguridad:

Prohibido generar o inventar nombres de establecimientos comerciales que no figuren en la base de datos del MVP.

No procesar intenciones transaccionales (reservas, pagos, compra de entradas); la skill es de uso exclusivo para descubrimiento.

## Secuencia de Ejecución (Workflow)
### Fase A: Procesamiento y Limpieza de Entrada
Extraer palabras clave relacionadas con la categoría deseada desde el texto crudo del usuario.

Normalizar la entrada: convertir a minúsculas y limpiar espacios en blanco periféricos para evitar fallos de coincidencia.

### Fase B: Reglas de Decisión
CASO: La palabra clave hace match con alguna categoría en los registros de la base de datos.

Acción: Extraer el listado de recintos, encapsularlos en un arreglo y devolverlos al proceso principal.

CASO: La búsqueda no genera coincidencias (0 resultados).

Acción: Interrumpir el flujo de iteración y retornar un estado de alerta predefinido ("No se encontraron recintos para esta categoría").

CASO: El prompt del usuario es ambiguo y carece de categoría clara (ej. "quiero salir").

Acción: Retornar instrucción para que el LLM solicite parámetros más específicos al usuario.

### Fase C: Integración de Respuesta
Estructurar los resultados válidos en un formato de fácil lectura (JSON o lista plana).

Retornar el bloque de datos a la clase principal del agente (NightlifeGuideAgent) para la síntesis de la respuesta final.

Comprobación de Comportamiento (Casos de Uso)
Escenario 1: Match Exacto
Entrada del Usuario: "Ando buscando zonas llenas de bares para este fin de semana."

Procesamiento de la Skill:

Extracción del término clave: bares.

Escaneo en estructura de datos interna.

Coincidencia detectada en el registro The Sophisticated.

Retorno Interno (Hacia el Agente):
```text
{
  "status": "success",
  "data": ["The Sophisticated"],
  "message": "Resultados obtenidos correctamente."
}
```
## 4. Matriz de Control de Errores e Infraestructura (Guardrails)

El sistema integra un diseño de tolerancia a fallos y validaciones en tres niveles críticos:

| Componente | Tipo de Validación | Mecanismo de Control |
| :--- | :--- | :--- |
| **Infraestructura** | Resolución de Rutas | Uso de `os.path.abspath(__file__)` en tiempo de ejecución para evitar excepciones `FileNotFoundError` causadas por diferencias de directorio de trabajo actual (*CWD*) del evaluador. |
| **Firma de Skills** | `TypeError` Estricto | El método `register_skill` inspecciona mediante `hasattr()` que cualquier objeto inyectado implemente el método formal `.execute()`, frenando inicializaciones corruptas. |
| **Sanitización** | Normalización de Cadenas | Limpieza automática de espacios huérfanos (`.strip()`) y conversión a minúsculas (`.lower()`) en los prompts de entrada para asegurar la coincidencia exacta de datos. |

## 5. Ciclo de Vida del Set de Datos (Estructura de Entrada)
El sistema procesa un archivo persistido externamente denominado zonas_mvp.json. Las entidades consumidas por la arquitectura siguen la siguiente interfaz estructural obligatoria:
```text
[
  {
    "name": "Club Elegance",
    "category": "discoteca",
    "zone": "Centro Histórico",
    "description": "Discoteca de alta gama con DJ residente",
    "safety_level": "Alto"
  }
]
```
El agente de IA evalúa dinámicamente las propiedades del JSON. Si la propiedad restrictions incluye "filtrar_seguridad", el agente descarta en tiempo de ejecución aquellos locales cuyo valor en safety_level no sea estrictamente "Alto", modificando su comportamiento sin alterar los algoritmos de búsqueda.

## Instrucciones de Despliegue y Ejecución
Asegúrese de contar con un entorno local basado en Python 3.8 o superior. El sistema utiliza exclusivamente la librería estándar del lenguaje para optimizar el rendimiento, asegurar la máxima portabilidad y garantizar una ejecución libre de dependencias externas en el entorno de evaluación.

Clone este repositorio en su máquina local.

Asegúrese de que los archivos main.py, agent.py, skills.py y zonas_mvp.json se encuentren en el mismo nivel del directorio.

Ejecute el script principal desde su terminal:
```text
python3 main.py
```
