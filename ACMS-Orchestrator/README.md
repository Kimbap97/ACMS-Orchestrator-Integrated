# 🛡️ ACMS-Orchestrator: Advanced Cyber-Security Monitoring Suite

**Proyecto de Integración Multilingüe y Orquestación con Docker**
*Por un Estudiante de Analista Programador con enfoque en Ciberseguridad e IA.*

## 📋 Descripción General
ACMS-Orchestrator es una suite de monitoreo de seguridad de alto rendimiento diseñada para demostrar la interoperabilidad entre múltiples lenguajes de programación y tecnologías de infraestructura. El sistema simula un entorno de defensa en profundidad, desde la captura de tráfico de bajo nivel hasta la gestión centralizada de incidentes.

---

## 🛠️ Arquitectura y Tecnologías
Este ecosistema utiliza **Docker Compose** para orquestar los siguientes servicios independientes:

* **Analizador de Tráfico (C++)**: Agente de alto rendimiento que realiza sniffing de red y reporta anomalías mediante `libcurl`.
* **Gestor de Amenazas (Django & SQL)**: Núcleo del sistema que procesa y almacena registros de auditoría de forma persistente y segura.
* **Automatización de Auditoría (Python)**: Scripts de soporte para el descubrimiento de servicios y escaneo de puertos.
* **Monitoreo en Tiempo Real (JavaScript)**: Interfaz dinámica para la visualización de alertas críticas.
* **Base de Datos (PostgreSQL)**: Persistencia de datos robusta para el almacenamiento de logs de auditoría.



---

## 📁 Estructura del Proyecto
* `/sniffer`: Código fuente en C++ y Dockerfile de compilación.
* `/backend`: Aplicación Django, modelos SQL y lógica de negocio.
* `/agent`: Scripts de automatización en Python.
* `/static`: Scripts de JavaScript para la interfaz de monitoreo.

## 🚀 Despliegue con Docker
Para ejecutar la suite completa en un entorno aislado:

1. Clonar el repositorio.
2. Asegurar que Docker y Docker Compose estén instalados.
3. Ejecutar: `docker-compose up --build`

---