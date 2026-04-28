Sistema de Gestión Software FJ
# Sistema Integral de Gestión de Clientes, Servicios y Reservas

Este proyecto implementa un sistema integral de gestión para la empresa "Software FJ", diseñado para manejar clientes, servicios y reservas. Desarrollado completamente bajo los principios de la Programación Orientada a Objetos (POO), el sistema destaca por su robusto manejo de excepciones y la ausencia de bases de datos, utilizando exclusivamente objetos y listas para la gestión de datos, y archivos para el registro de eventos y errores (logs).

## Características Principales

*   **Programación Orientada a Objetos (POO):** Rigurosa aplicación de abstracción, herencia, polimorfismo y encapsulación.
*   **Manejo Avanzado de Excepciones:** Incluye excepciones personalizadas y el uso de bloques `try/except`, `try/except/else`, `try/except/finally`, y encadenamiento de excepciones (`raise ... from e`).
*   **Registro de Logs:** Todos los errores y eventos importantes se registran en un archivo `logs.txt` para mantener la estabilidad y trazabilidad del sistema.
*   **Modular y Extensible:** Diseño que facilita la adición de nuevos servicios o funcionalidades.
*   **Sin Base de Datos:** Toda la gestión de datos se realiza en memoria mediante objetos y estructuras de datos de Python.

## Estructura del Código

El sistema está organizado en las siguientes clases y módulos:

### 1. Funcionalidades Auxiliares

*   `registrar_log(mensaje)`: Función para escribir mensajes de eventos o errores en el archivo `logs.txt`.

### 2. Excepciones Personalizadas

Se han definido clases de excepción específicas para distintos módulos del sistema, lo que permite un manejo de errores más granular:
*   `ErrorSistema`: Clase base para todos los errores del sistema.
*   `ErrorCliente`: Errores relacionados con la gestión de clientes.
*   `ErrorServicio`: Errores relacionados con la gestión de servicios.
*   `ErrorReserva`: Errores relacionados con la gestión de reservas.

### 3. Clases Principales

*   **`Entidad` (Clase Abstracta):** Define una interfaz común (`mostrar_info`) para todas las entidades del sistema, promoviendo la abstracción.
*   **`Cliente`:**
    *   Gestiona la información de los clientes (`nombre`, `correo`).
    *   Implementa encapsulación (`__nombre`, `__correo`) y validaciones robustas (ej. nombre no vacío, formato de correo).
*   **`Servicio` (Clase Abstracta):**
    *   Base para todos los tipos de servicios, con un método abstracto `calcular_costo`.
    *   **Servicios Específicos:** Heredan de `Servicio` e implementan el polimorfismo para calcular costos y mostrar información específica:
        *   `ServicioSala`: Alquiler de salas.
        *   `AlquilerEquipo`: Alquiler de equipos.
        *   `Asesoria`: Asesorías especializadas.
*   **`Reserva`:**
    *   Integra un `Cliente`, un `Servicio` y una `duracion`.
    *   Maneja el `estado` de la reserva (Pendiente, Confirmada, Cancelada).
    *   Métodos para `confirmar()`, `cancelar()` y `procesar()` la reserva, con un manejo exhaustivo de excepciones.

## Simulación de Operaciones

El módulo `simulacion()` demuestra la funcionalidad del sistema, incluyendo:
*   Creación de clientes válidos e inválidos.
*   Creación de servicios.
*   Realización de reservas válidas e inválidas.
*   Cálculo de costos (con y sin descuentos).
*   Confirmación y cancelación de reservas.
*   Todos los escenarios están envueltos en bloques `try-except` para mostrar el manejo de errores y el registro en `logs.txt`.

## Cómo Ejecutar el Proyecto

1.  Asegúrate de tener Python 3.x instalado.
2.  Guarda el código fuente (`Software_FJ_Bedoya.py`) en tu máquina local.
3.  Abre una terminal o línea de comandos.
4.  Navega hasta el directorio donde guardaste el archivo.
5.  Ejecuta el script:
    ```bash
    python Software_FJ_Bedoya.py
