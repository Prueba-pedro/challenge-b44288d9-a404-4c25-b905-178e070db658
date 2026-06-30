# Diseño y Desarrollo de una API REST para Gestión de Productos

En el contexto de una tienda en línea, debes diseñar y desarrollar una API REST que gestione productos. La API debe permitir la creación, lectura, actualización y eliminación de productos, asegurando la validación de datos y la gestión de errores. Los productos tienen atributos como nombre, precio, stock y categoría. Debes asegurar que los nombres de productos sean únicos y que los precios no sean negativos. La API debe ser idempotente para las operaciones de creación y actualización de productos.

## Informacion General

| Campo | Valor |
|-------|-------|
| **Tema** | API REST con FastAPI y SQLAlchemy |
| **Nivel** | junior-l1 |
| **Tipo** | practical |
| **Tiempo estimado** | 8 horas |

## Fases del Reto

### Fase 0: Configuración del Proyecto

**Objetivo:** Obtener el proyecto base funcional enviando el Código Base a un asistente de IA, que lo analizará, corregirá errores y generará un ZIP listo para usar.

**Tiempo estimado:** 15-30 minutos

**Instrucciones:**

- Asegúrate de tener instalado para ejecutar el proyecto: Un IDE o editor de código.
- Copia todo el contenido del campo **Código Base** de este reto — incluyendo el texto de instrucciones que aparece al inicio.
- Abre un asistente de IA (Claude en claude.ai, ChatGPT o Gemini — se recomienda Claude), pega el contenido copiado en el chat y envíalo.
- El asistente analizará los archivos, corregirá errores y generará un archivo ZIP descargable. Descárgalo y extráelo en la carpeta donde quieras trabajar.
- Verifica que el proyecto arranca sin errores.

**Entregable:** El proyecto compila/arranca sin errores.

<details>
<summary>Pistas de conocimiento</summary>

- Copia el Código Base completo incluyendo el texto de instrucciones al inicio — esas instrucciones le indican al asistente exactamente qué hacer con los archivos.
- Si el asistente no genera el ZIP automáticamente al terminar el análisis, escríbele: "genera el ZIP ahora".
- Si el proyecto tiene errores al arrancar, comparte el mensaje de error con el mismo asistente para que lo corrija.

</details>

### Fase 1: Definición del Modelo de Datos

**Objetivo:** Definir el modelo de datos para los productos, asegurando la unicidad del nombre y la validación del precio.

**Tiempo estimado:** 2 horas

**Instrucciones:**

- Define el modelo de datos para los productos, incluyendo los atributos necesarios.
- Asegura que el nombre del producto sea único y que el precio no sea negativo.
- Describe los criterios de aceptación para esta fase.

**Entregable:** Modelo de datos definido y validado.

<details>
<summary>Pistas de conocimiento</summary>

- Considera las restricciones de unicidad y validación al definir el modelo.
- Piensa en cómo manejarás los errores de validación.

</details>

### Fase 2: Implementación de Endpoints CRUD

**Objetivo:** Implementar los endpoints CRUD para la gestión de productos, asegurando la idempotencia en las operaciones de creación y actualización.

**Tiempo estimado:** 4 horas

**Instrucciones:**

- Implementa los endpoints para crear, leer, actualizar y eliminar productos.
- Asegura que las operaciones de creación y actualización sean idempotentes.
- Describe los criterios de aceptación para esta fase.

**Entregable:** Endpoints CRUD implementados y verificados.

<details>
<summary>Pistas de conocimiento</summary>

- Considera cómo manejarás la idempotencia en las operaciones de creación y actualización.
- Piensa en cómo manejarás los errores en los endpoints.

</details>

### Fase 3: Pruebas y Validación

**Objetivo:** Realizar pruebas unitarias y de integración para asegurar la funcionalidad y robustez de la API.

**Tiempo estimado:** 2 horas

**Instrucciones:**

- Realiza pruebas unitarias para los modelos y endpoints.
- Realiza pruebas de integración para asegurar la funcionalidad completa de la API.
- Describe los criterios de aceptación para esta fase.

**Entregable:** Pruebas unitarias y de integración realizadas y documentadas.

<details>
<summary>Pistas de conocimiento</summary>

- Considera diferentes escenarios de prueba, incluyendo casos de borde y errores.
- Piensa en cómo documentarás las pruebas y los resultados.

</details>

## Dimensiones Evaluadas

- **queEs**: ¿Qué es un modelo de datos y por qué es importante en el desarrollo de una API REST?
- **paraQueSirve**: ¿Para qué sirven los endpoints CRUD en una API REST y cómo se implementan?
- **comoSeUsa**: ¿Cómo se asegura la idempotencia en las operaciones de una API REST?
- **erroresComunes**: ¿Cuáles son los errores comunes al desarrollar una API REST y cómo se manejan?
- **queDecisionesImplica**: ¿Qué decisiones implica el diseño y desarrollo de una API REST para asegurar su robustez y funcionalidad?

## Criterios de Evaluacion

- Definición correcta del modelo de datos con validaciones apropiadas.
- Implementación de endpoints CRUD idempotentes.
- Realización de pruebas unitarias y de integración con cobertura adecuada.

---

*Reto generado automaticamente por Challenge Generator - Pragma*
