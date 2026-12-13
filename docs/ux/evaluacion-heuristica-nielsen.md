# Evaluación heurística de Nielsen de ChuspaSocial

## 1. Objetivo y alcance

Evaluar mediante inspección experta la usabilidad de las pantallas principales de ChuspaSocial, aplicando las diez heurísticas de Jakob Nielsen. El alcance comprende:

- Muro general: `src/index.php`.
- Muro de una materia: `src/course.php`.
- Marketplace: `src/marketplace.php`.
- Alta y edición de publicaciones del Marketplace: `src/listing_edit.php`.
- Perfil de usuario: `src/profile.php`.
- Moderación de reportes: `src/moderation.php`.

Se revisaron también las plantillas Mustache que participan en los flujos del muro y del Marketplace: `src/templates/wall.mustache`, `src/templates/post.mustache`, `src/templates/comments.mustache` y `src/templates/listing.mustache`. Las pantallas de perfil, edición de libros y moderación generan su contenido principalmente mediante Moodle PHP/HTML y formularios Moodle; no se identificó una plantilla Mustache específica para ellas en el código revisado.

**Método y limitación:** inspección heurística estática del código de la rama `dev`. No se ejecutó una prueba con usuarios ni se verificaron visualmente todos los estados en un navegador. Por ello, las severidades son estimaciones de impacto potencial basadas en los elementos implementados y deben contrastarse con pruebas de uso.

## 2. Escala de severidad

| Valor | Interpretación |
| ---: | --- |
| 0 | No se identifica un problema de usabilidad en el alcance inspeccionado. |
| 1 | Problema cosmético; no dificulta completar la tarea. |
| 2 | Problema menor; puede causar dudas o pasos adicionales. |
| 3 | Problema importante; puede dificultar una tarea frecuente o provocar errores. |
| 4 | Problema crítico; impide completar una tarea esencial o puede causar consecuencias graves. |

Los valores de la matriz corresponden a la severidad estimada para cada pantalla y heurística. Un 0 significa que no se encontró evidencia suficiente de un problema en la inspección, no que la pantalla haya superado una prueba formal.

## 3. Matriz de evaluación

| N.º | Heurística de Nielsen | `index.php` | `course.php` | `marketplace.php` | `listing_edit.php` | `profile.php` | `moderation.php` |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Visibilidad del estado del sistema | 2 | 2 | 1 | 1 | 1 | 1 |
| 2 | Correspondencia entre el sistema y el mundo real | 1 | 1 | 1 | 2 | 1 | 2 |
| 3 | Control y libertad del usuario | 2 | 2 | 1 | 1 | 2 | 3 |
| 4 | Consistencia y estándares | 3 | 2 | 1 | 1 | 2 | 1 |
| 5 | Prevención de errores | 2 | 2 | 2 | 2 | 1 | 3 |
| 6 | Reconocimiento antes que recuerdo | 1 | 1 | 1 | 2 | 2 | 2 |
| 7 | Flexibilidad y eficiencia de uso | 2 | 1 | 1 | 1 | 2 | 2 |
| 8 | Diseño estético y minimalista | 1 | 1 | 1 | 1 | 2 | 2 |
| 9 | Ayuda para reconocer, diagnosticar y recuperarse de errores | 2 | 2 | 2 | 2 | 1 | 2 |
| 10 | Ayuda y documentación | 1 | 1 | 1 | 2 | 1 | 2 |

### 3.1. Heurística 1: Visibilidad del estado del sistema

El sistema debe informar oportunamente qué está ocurriendo y confirmar el resultado de las acciones.

- **Muro general — severidad 2:** `src/index.php` procesa la publicación y redirige al mismo muro para evitar envíos duplicados. En el flujo inspeccionado no se pasa un mensaje explícito de publicación exitosa.
- **Muro de materia — severidad 2:** `src/course.php` también redirige después de publicar, sin una confirmación visible específica en ese flujo.
- **Marketplace — severidad 1:** `src/marketplace.php` diferencia las pestañas y presenta un mensaje cuando no hay resultados; no se observa un indicador específico de progreso de búsqueda.
- **Edición de libro — severidad 1:** `src/listing_edit.php` muestra una notificación de éxito después de guardar y redirige al detalle del libro.
- **Perfil — severidad 1:** `src/profile.php` muestra contadores y listas, pero no ofrece indicadores adicionales para la carga de publicaciones.
- **Moderación — severidad 1:** `src/moderation.php` confirma la acción de ocultar mediante una notificación de éxito y redirección.

**Recomendación:** mantener los mensajes de éxito existentes en edición y moderación y añadir confirmaciones equivalentes al publicar en ambos muros. La confirmación debe indicar que la publicación fue registrada y evitar que el usuario vuelva a enviarla.

### 3.2. Heurística 2: Correspondencia entre el sistema y el mundo real

La interfaz debe utilizar términos familiares y presentar la información en un orden comprensible para sus usuarios.

- **Muros — severidad 1:** `src/classes/form/post_form.php` utiliza etiquetas de publicación, imágenes y etiquetas temáticas; el contenido de los posts se presenta mediante `src/templates/post.mustache`.
- **Marketplace — severidad 1:** `src/marketplace.php` separa los libros asociados a materias del buscador. Las tarjetas muestran título, autor, precio y materias en `src/templates/listing.mustache`.
- **Edición de libro — severidad 2:** `src/classes/form/listing_form.php` solicita título, autor, descripción, precio, materias, fotos y contacto. El código no añade ejemplos de formato o una explicación contextual para los campos de precio y contacto.
- **Perfil — severidad 1:** `src/profile.php` presenta seguidores, seguidos y publicaciones con términos habituales.
- **Moderación — severidad 2:** `src/moderation.php` muestra el tipo e identificador del elemento reportado, motivo, usuario y fecha. Conviene comprobar con moderadores si el identificador técnico y el motivo se entienden sin explicación adicional.

**Recomendación:** añadir texto de ayuda breve en el campo de precio (incluida la moneda esperada) y presentar los motivos de reporte con etiquetas comprensibles para el moderador, conservando los valores internos para el procesamiento.

### 3.3. Heurística 3: Control y libertad del usuario

Deben existir salidas claras y posibilidad de cancelar o corregir acciones.

- **Muros — severidad 2:** las plantillas `src/templates/post.mustache` y `src/templates/comments.mustache` muestran controles para reaccionar, reportar y comentar. El flujo de publicación redirige tras guardar; la inspección no muestra una opción de deshacer el envío.
- **Marketplace — severidad 1:** `src/marketplace.php` permite cambiar entre las pestañas de materias y búsqueda.
- **Edición de libro — severidad 1:** `src/classes/form/listing_form.php` incorpora los botones estándar de guardar y cancelar; `src/listing_edit.php` define una URL de cancelación.
- **Perfil — severidad 2:** `src/profile.php` permite abrir las listas de seguidores y seguidos mediante enlaces, pero no presenta un control específico para volver desde esas listas al resumen del perfil más allá de la navegación del navegador.
- **Moderación — severidad 3:** `src/moderation.php` ejecuta `resolve_and_hide()` al enviar la acción de ocultar. No se observa en esa pantalla un paso de confirmación previo ni una acción de deshacer.

**Recomendación:** incorporar una confirmación previa a ocultar contenido, mostrando qué publicación o elemento será afectado. Después de la acción, informar claramente el resultado y ofrecer una vía de revisión o restauración si la política de moderación lo permite.

### 3.4. Heurística 4: Consistencia y estándares

Los controles, términos y patrones de navegación deben comportarse de forma coherente entre pantallas.

- **Muro general — severidad 3:** `src/index.php` obtiene publicaciones por páginas de 20, pero en el código inspeccionado no muestra controles de paginación ni una acción de carga adicional.
- **Muro de materia — severidad 2:** `src/course.php` sí calcula si existe una página siguiente y muestra enlaces anterior/siguiente. La diferencia respecto al muro general puede hacer pensar que ambos muros tienen comportamientos distintos.
- **Marketplace — severidad 1:** `src/marketplace.php` utiliza pestañas y navegación anterior/siguiente para los resultados.
- **Edición de libro — severidad 1:** `src/listing_edit.php` utiliza el formulario estándar de Moodle y añade navegación de migas de pan.
- **Perfil — severidad 2:** `src/profile.php` presenta las publicaciones en contenedores HTML propios, mientras los muros utilizan las tarjetas de `src/templates/post.mustache`.
- **Moderación — severidad 1:** `src/moderation.php` utiliza una tabla Moodle con encabezados y una acción por reporte.

**Recomendación:** unificar el mecanismo de navegación del muro general y el muro de materia. Reutilizar la presentación de publicaciones de `wall.mustache`/ `post.mustache` en el perfil, siempre que los datos disponibles lo permitan.

### 3.5. Heurística 5: Prevención de errores

Es preferible prevenir errores antes de que ocurran y solicitar confirmación para acciones de impacto.

- **Muros — severidad 2:** `src/classes/form/post_form.php` valida que el contenido no esté vacío y limita su longitud; esta prevención reduce publicaciones accidentales sin texto.
- **Marketplace — severidad 2:** `src/marketplace.php` limita el valor de la pestaña a `courses` o `search` y normaliza la página solicitada.
- **Edición de libro — severidad 2:** `src/classes/form/listing_form.php` marca título, autor y precio como obligatorios y valida que el precio sea decimal y mayor que cero.
- **Perfil — severidad 1:** `src/profile.php` exige un identificador de usuario y comprueba que el usuario exista y no esté eliminado.
- **Moderación — severidad 3:** `src/moderation.php` exige una clave de sesión válida para ocultar contenido, pero la interfaz no muestra una confirmación previa que permita revisar el elemento seleccionado.

**Recomendación:** conservar las validaciones existentes del formulario de publicación y del formulario de libro. En moderación, añadir confirmación con el identificador y resumen del contenido antes de ejecutar la acción irreversible.

### 3.6. Heurística 6: Reconocimiento antes que recuerdo

Las opciones y la información necesaria deben estar visibles, sin exigir que el usuario recuerde instrucciones de otras pantallas.

- **Muros — severidad 1:** `src/templates/post.mustache` presenta acciones de reacción y reporte junto a cada publicación; `src/templates/comments.mustache` muestra el campo para escribir comentarios.
- **Marketplace — severidad 1:** las pestañas, el campo de búsqueda y los datos principales de cada libro están visibles en `src/marketplace.php` y `src/templates/listing.mustache`.
- **Edición de libro — severidad 2:** `src/classes/form/listing_form.php` presenta los campos del formulario, pero no incluye ejemplos de entrada ni instrucciones breves junto a todos ellos.
- **Perfil — severidad 2:** `src/profile.php` muestra contadores enlazados, aunque la pantalla no presenta una navegación de pestañas que marque de forma persistente si se está viendo seguidores o seguidos.
- **Moderación — severidad 2:** la tabla de `src/moderation.php` identifica columnas y acciones, pero el resumen del contenido se limita a un texto abreviado de hasta 100 caracteres.

**Recomendación:** mostrar ayudas breves en los campos que admiten formatos específicos y ampliar el contexto del reporte con un enlace claro al contenido original, manteniendo la tabla legible.

### 3.7. Heurística 7: Flexibilidad y eficiencia de uso

La interfaz debe permitir que usuarios frecuentes completen tareas con pocos pasos, sin perjudicar a usuarios nuevos.

- **Muro general — severidad 2:** `src/index.php` establece 20 publicaciones por página, pero no expone navegación para continuar el recorrido.
- **Muro de materia — severidad 1:** `src/course.php` utiliza paginación anterior/siguiente.
- **Marketplace — severidad 1:** `src/marketplace.php` permite alternar entre libros de materias del usuario y búsqueda por texto.
- **Edición de libro — severidad 1:** `src/classes/form/listing_form.php` ofrece autocompletado de materias y carga múltiple de hasta tres fotos.
- **Perfil — severidad 2:** `src/profile.php` define paginación para las listas de seguidores/seguidos, pero recupera las publicaciones del usuario sin aplicar la variable de página a esa consulta.
- **Moderación — severidad 2:** `src/moderation.php` recupera todos los reportes abiertos en una consulta y no implementa paginación en la pantalla inspeccionada.

**Recomendación:** añadir paginación a las publicaciones del perfil y a la lista de reportes cuando el volumen pueda crecer. La paginación debe conservar el filtro o contexto actual.

### 3.8. Heurística 8: Diseño estético y minimalista

La pantalla debe mostrar información relevante y evitar elementos que distraigan o dificulten la lectura.

- **Muros — severidad 1:** `src/templates/post.mustache` agrupa autor, fecha, contenido, etiquetas y acciones en una tarjeta.
- **Marketplace — severidad 1:** `src/templates/listing.mustache` organiza título, autor, precio, materias y disponibilidad en una tarjeta.
- **Edición de libro — severidad 1:** el formulario de `src/classes/form/listing_form.php` agrupa los campos necesarios para registrar el libro.
- **Perfil — severidad 2:** `src/profile.php` presenta las publicaciones en bloques simples de contenido y fecha, con menos jerarquía visual que las tarjetas del muro.
- **Moderación — severidad 2:** la tabla de `src/moderation.php` concentra cinco columnas; el contenido resumido y los datos de usuario pueden resultar densos cuando existan muchos reportes.

**Recomendación:** reutilizar componentes visuales existentes para las publicaciones del perfil y mantener la tabla de moderación con resúmenes breves, separación visual clara y acciones alineadas por fila.

### 3.9. Heurística 9: Ayuda para reconocer, diagnosticar y recuperarse de errores

Los mensajes deben explicar el problema en lenguaje claro y orientar al usuario hacia una solución.

- **Muros — severidad 2:** `src/classes/form/post_form.php` define errores para contenido vacío y longitud máxima. Conviene comprobar que los mensajes se muestren junto al campo y con instrucciones suficientes.
- **Marketplace — severidad 2:** `src/marketplace.php` evita exponer detalles de base de datos y lanza un error genérico ante una excepción DML; el mensaje genérico protege datos internos, pero no orienta al usuario sobre cómo continuar.
- **Edición de libro — severidad 2:** `src/classes/form/listing_form.php` devuelve un error específico para precio inválido.
- **Perfil — severidad 1:** `src/profile.php` valida el usuario solicitado y utiliza notificación informativa cuando una lista no tiene resultados.
- **Moderación — severidad 2:** `src/moderation.php` informa cuando el contenido reportado ya no existe y presenta una notificación de éxito tras ocultarlo.

**Recomendación:** mantener los detalles técnicos en los registros del servidor y mostrar mensajes orientados a la acción, por ejemplo, indicar que la búsqueda no pudo completarse y sugerir reintentar más tarde.

### 3.10. Heurística 10: Ayuda y documentación

La interfaz debe ofrecer orientación contextual y documentación accesible cuando la tarea no sea evidente.

- **Muros — severidad 1:** el formulario de publicación utiliza etiquetas de idioma de Moodle, pero no se observa una ayuda contextual específica para explicar etiquetas, reacciones o reportes.
- **Marketplace — severidad 1:** las pestañas y el campo de búsqueda tienen etiquetas, pero no se observa una guía contextual sobre cómo buscar libros.
- **Edición de libro — severidad 2:** `src/classes/form/listing_form.php` presenta los campos mediante etiquetas, aunque no documenta en la pantalla qué información de contacto conviene publicar ni el formato del precio.
- **Perfil — severidad 1:** la pantalla presenta contadores y publicaciones sin una ayuda adicional; las acciones disponibles son limitadas.
- **Moderación — severidad 2:** `src/moderation.php` muestra los datos del reporte y la acción para ocultar, pero no incluye una explicación contextual del alcance de esa acción.

**Recomendación:** incorporar textos de ayuda breves junto a las tareas que requieren decisiones —publicar un libro, reportar contenido y ocultar una publicación— y enlazar la documentación ampliada si existe.

## 4. Cinco hallazgos prioritarios

Los siguientes hallazgos se priorizan por su impacto potencial en tareas centrales y por la evidencia observable en el código inspeccionado.

| Prioridad | Hallazgo y evidencia | Severidad | Propuesta verificable |
| ---: | --- | ---: | --- |
| 1 | **Navegación incompleta en el muro general.** `src/index.php` solicita publicaciones en bloques de 20, pero no muestra navegación anterior/siguiente ni un control de carga adicional, a diferencia de `src/course.php` y `src/templates/wall.mustache`. | 3 | Incorporar paginación o carga adicional en el muro general. Verificar con más de 20 publicaciones que el usuario pueda acceder a todas y regresar a la página anterior sin perder el contexto. |
| 2 | **Ocultar un reporte sin confirmación previa.** `src/moderation.php` ejecuta `report_service::resolve_and_hide()` al recibir el parámetro `hide` y una clave de sesión válida. | 3 | Mostrar una confirmación que identifique el elemento y permita cancelar. Verificar que cancelar no cambie el estado y confirmar ejecute la acción una sola vez. |
| 3 | **Publicaciones del perfil sin paginación.** `src/profile.php` recupera las publicaciones del usuario con `get_records_select()`; la variable `$page` se utiliza para seguidores/seguidos, pero no limita la consulta de publicaciones. | 2 | Paginar las publicaciones del perfil. Verificar con más de 20 entradas que se muestren por bloques y que los enlaces de navegación mantengan el usuario consultado. |
| 4 | **Presentación inconsistente de publicaciones.** Los muros utilizan `src/templates/wall.mustache` y `src/templates/post.mustache`, mientras `src/profile.php` imprime el contenido y la fecha en bloques HTML propios. | 2 | Reutilizar la tarjeta de publicación o un componente común en el perfil. Verificar que autor, fecha, contenido y estados se presenten de forma coherente en ambas vistas. |
| 5 | **Ayuda insuficiente en el formulario de libros.** `src/classes/form/listing_form.php` solicita precio, contacto, descripción, materias y fotos; solo el precio tiene validación personalizada y no se observan ejemplos de formato junto a los campos. | 2 | Añadir instrucciones breves para precio/moneda, contacto y fotos. Verificar que una persona pueda completar el formulario de prueba sin tener que consultar instrucciones externas. |

## 5. Referencias de implementación inspeccionadas

### Pantallas PHP

- `src/index.php`: muro general, formulario de publicación y renderizado de `local_chuspasocial/wall`.
- `src/course.php`: muro por materia, formulario, reacciones y paginación.
- `src/marketplace.php`: pestañas, búsqueda, resultados y paginación del Marketplace.
- `src/listing_edit.php`: creación/edición de libros, guardado, cancelación y redirección.
- `src/profile.php`: datos del usuario, seguidores, seguidos y publicaciones.
- `src/moderation.php`: listado de reportes abiertos, resumen del contenido y acción de ocultar.

### Formularios y plantillas

- `src/classes/form/post_form.php`: campos y validaciones de publicaciones.
- `src/classes/form/listing_form.php`: campos y validación del formulario de libros.
- `src/templates/wall.mustache`: contenedor del muro, estado vacío y control opcional de carga adicional.
- `src/templates/post.mustache`: tarjeta de publicación, reacciones, reporte y enlace de edición.
- `src/templates/comments.mustache`: listado y campo de comentarios.
- `src/templates/listing.mustache`: tarjeta de libro y datos de disponibilidad.

## 6. Conclusión

La inspección identifica oportunidades de mejora principalmente en la continuidad de navegación, la confirmación de acciones de moderación, la paginación del perfil y la consistencia de presentación entre el muro y el perfil. Los formularios ya contienen validaciones útiles, pero pueden ofrecer orientación contextual más clara.

Las severidades son una priorización inicial derivada de la inspección del código. Antes de implementar cambios de interfaz, se recomienda validar los cinco hallazgos prioritarios mediante tareas con estudiantes y moderadores, registrando si completan las actividades, los errores y las dudas observadas.
