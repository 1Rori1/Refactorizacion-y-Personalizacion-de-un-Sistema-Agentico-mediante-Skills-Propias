# Refactorizacion-y-Personalizacion-de-un-Sistema-Agentico-mediante-Skills-Propias

# Sistema Arquitectónico Multi-Agente: Mapeo de Ocio Nocturno (MVP)

Este repositorio contiene la arquitectura refactorizada para el procesamiento inteligente de intenciones de usuario orientadas al descubrimiento de locales y zonas de entretenimiento dentro del MVP de vida nocturna. 

El núcleo del desarrollo se centra en la erradicación de lógicas monolíticas, aislando los algoritmos de búsqueda y las configuraciones funcionales en entidades totalmente autónomas.

## 1. Patrones de Diseño Implementados

*   **Pattern Strategy (Estrategia):** Encapsulado directamente en `skills.py`. Permite que la lógica de búsqueda y filtrado de datos funcione de forma independiente, haciendo viable mutar o sustituir el algoritmo o la base de datos sin alterar al agente conversacional.
*   **Template Method:** Codificado en `BaseAgentTemplate` (`agent.py`). Define el esqueleto del ciclo de vida del agente (configuración de logs, inicialización, registro estricto de herramientas), delegando la ejecución del flujo de interacción final a la subclase especializada.
*   **Inyección de Dependencias:** El set de datos del MVP se desacopla del código del agente y es provisto dinámicamente desde `main.py` hacia las habilidades en su inicialización.

## 2. Mapa Arquitectónico del Directorio

```text
├── main.py         # Punto de entrada operacional, suite de pruebas y carga de datos.
├── agent.py        # Abstracción base del ciclo de vida e implementación del agente.
└── skills.py       # Habilidades atómicas y manejo específico de filtrado de datos.
```

## 3. Matriz de Control de Errores e Infraestructura (Guardrails)

El sistema integra excepciones personalizadas y validaciones en dos niveles críticos:

Validación de Firma de Skills (AgentConfigError): Si un desarrollador intenta registrar un módulo o skill que carezca del método formal .execute(), el sistema frena la inicialización de inmediato para evitar fallos silenciosos en producción.

Sanitización Automática de Entrada: Métodos dedicados de limpieza normalizan las cadenas de texto del usuario previniendo excepciones por mayúsculas, espacios huérfanos o inyecciones vacías.

## 4. Instrucciones de Despliegue y Ejecución
Asegúrese de contar con un entorno local basado en Python 3.8 o superior. El sistema utiliza únicamente la librería estándar para optimizar el rendimiento y portabilidad en microservicios.

Para correr el flujo completo de evaluación de intenciones con sus respectivas salidas por consola, ejecute:

```python3 main.py```

### El sistema implementa tipado estático, herencia abstracta formal (`abc`), manejo robusto de excepciones personalizadas y logs de eventos de auditoría para simular un desarrollo empresarial estructurado. La división de responsabilidades se garantiza mediante contratos estrictos entre el objeto que almacena los datos, el componente que los procesa y el agente que interactúa con el usuario.

