# Suite de regresión manual: permisos, aislamiento de cursos y moderación

## 1. Objetivo y alcance

### Objetivo

Verificar de forma manual que ChuspaSocial no filtra publicaciones entre cursos, que una publicación moderada deja de ser visible en todas las superficies y que un usuario sin capability no puede ejecutar acciones restringidas.

### Dentro del alcance

| Área | Ruta o pantalla | Código de referencia |
| --- | --- | --- |
| Muro de curso | `/local/chuspasocial/course.php?id=<CURSO_ID>` | `src/course.php` |
| Moderación | `/local/chuspasocial/moderation.php` | `src/moderation.php` |
| Muro general | `/local/chuspasocial/index.php` | `src/index.php` |
| Perfil de usuario | Pantalla de perfil del plugin (verificar ruta en `dev`) | `src/` |
| Búsqueda | Buscador del plugin (verificar ruta en `dev`) | `src/` |
| Lógica de publicaciones | Servicio de publicaciones | `src/classes/local/post_service.php` |
| Lógica de reportes | Servicio de reportes | `src/classes/local/report_service.php` |

### Fuera del alcance

- Pruebas de rendimiento y paginación (suite `SOC-PERF`).
- Pruebas de seguridad XSS y CSRF (suite `SOC-SEC`).
- Marketplace, mensajería y notificaciones.
- Pruebas automatizadas (PHPUnit y Behat).

## 2. Entorno y precondiciones

### Entorno

- Moodle 4.5 LTS local.
- PHP 8.1 a 8.3.
- MariaDB o PostgreSQL.
- Plugin enlazado en `moodle/local/chuspasocial`.
- Modo desarrollador activo o JS AMD compilado (`grunt amd`).
- Rama probada: `dev`. Registrar el commit SHA en el informe.

### Cuentas de prueba

| Usuario | Rol | Curso A | Curso B |
| --- | --- | --- | --- |
| `admin` | Administrador del sitio | Sí | Sí |
| `docente1` | Docente | Sí (editor) | No |
| `estudiante_a` | Estudiante | Sí | No |
| `estudiante_b` | Estudiante | No | Sí |
| `invitado` | Invitado | No | No |

### Datos previos

1. Crear Curso A y Curso B. Anotar sus IDs como `<CURSO_A_ID>` y `<CURSO_B_ID>`.
2. Con `estudiante_a`, publicar en Curso A: `Publicacion A1 aislamiento`.
3. Con `estudiante_b`, publicar en Curso B: `Publicacion B1 aislamiento`.
4. Con `estudiante_a`, publicar en Curso A: `Publicacion A2 moderable` (será la publicación a moderar).
5. Tener presentes los estados de reporte definidos en `report.php`: `STATUS_PENDING` = 0, `STATUS_REVIEWED` = 1, `STATUS_DISMISSED` = 2 y `STATUS_ACTIONED` = 3.

## 3. Casos de prueba

### SOC-REG-01

- **Tipo:** Válido
- **Escenario:** El estudiante del Curso A ve las publicaciones de su curso.
- **Datos de entrada:** usuario `estudiante_a`, URL `/local/chuspasocial/course.php?id=<CURSO_A_ID>`.
- **Pasos:**
  1. Iniciar sesión como `estudiante_a`.
  2. Abrir la URL indicada.
  3. Buscar `Publicacion A1 aislamiento` en el muro.
- **Resultado esperado:** se muestra `Publicacion A1 aislamiento`. No se muestra `Publicacion B1 aislamiento`.

### SOC-REG-02

- **Tipo:** Inválido
- **Escenario:** El estudiante del Curso A intenta abrir el muro del Curso B por URL directa.
- **Datos de entrada:** usuario `estudiante_a`, URL `/local/chuspasocial/course.php?id=<CURSO_B_ID>`.
- **Pasos:**
  1. Iniciar sesión como `estudiante_a`.
  2. Pegar la URL del Curso B en la barra de direcciones.
  3. Observar la respuesta.
- **Resultado esperado:** acceso denegado o redirección a la pantalla de inscripción. No aparece `Publicacion B1 aislamiento`.

### SOC-REG-03

- **Tipo:** Válido
- **Escenario:** El muro general no mezcla publicaciones de cursos ajenos.
- **Datos de entrada:** usuario `estudiante_b`, URL `/local/chuspasocial/index.php`.
- **Pasos:**
  1. Iniciar sesión como `estudiante_b`.
  2. Abrir el muro general.
  3. Buscar `Publicacion A1 aislamiento` y `Publicacion B1 aislamiento`.
- **Resultado esperado:** aparece `Publicacion B1 aislamiento`. No aparece ninguna publicación del Curso A.

### SOC-REG-04

- **Tipo:** Inválido
- **Escenario:** Publicar en un curso donde el usuario no está inscrito, modificando el identificador del curso en la petición.
- **Datos de entrada:** usuario `estudiante_a`, formulario de publicación del Curso A con el campo del curso cambiado a `<CURSO_B_ID>` (DevTools, pestaña Network o Elements).
- **Pasos:**
  1. Iniciar sesión como `estudiante_a` y abrir el muro del Curso A.
  2. Con DevTools, cambiar el ID de curso del envío a `<CURSO_B_ID>`.
  3. Enviar el texto `Intento cruzado A hacia B`.
  4. Iniciar sesión como `estudiante_b` y revisar el muro del Curso B.
- **Resultado esperado:** el servidor rechaza la petición con error de permisos. `Intento cruzado A hacia B` no aparece en el Curso B.

### SOC-REG-05

- **Tipo:** Borde
- **Escenario:** El docente del Curso A y el admin pueden ver el panel de moderación. El estudiante no.
- **Datos de entrada:** usuarios `docente1`, `admin` y `estudiante_a`, URL `/local/chuspasocial/moderation.php`.
- **Pasos:**
  1. Abrir la URL como `docente1` y anotar el resultado.
  2. Repetir como `admin`.
  3. Repetir como `estudiante_a`.
- **Resultado esperado:** `docente1` y `admin` ven el panel según su capability. `estudiante_a` recibe error de permisos o redirección, sin ver reportes.

### SOC-REG-06

- **Tipo:** Inválido
- **Escenario:** Un usuario sin capability reintenta una acción de moderación varias veces.
- **Datos de entrada:** usuario `estudiante_a`, acción de ocultar o moderar sobre `Publicacion A2 moderable` (copiar la petición desde DevTools como `curl` de una acción hecha por el docente y reenviarla con la sesión del estudiante).
- **Pasos:**
  1. Como `docente1`, capturar la petición de moderación en DevTools (Network, clic derecho, Copy as cURL). No ejecutarla aún.
  2. Iniciar sesión como `estudiante_a` y obtener su cookie `MoodleSession` y su `sesskey`.
  3. Reenviar la petición 3 veces con la cookie y el `sesskey` del estudiante.
  4. Recargar el muro del Curso A como `estudiante_a`.
- **Resultado esperado:** las 3 peticiones devuelven error de permisos (por ejemplo, `required_capability_exception`). `Publicacion A2 moderable` sigue visible y sin cambios de estado.

### SOC-REG-07

- **Tipo:** Válido
- **Escenario:** Un estudiante reporta una publicación y el reporte queda en estado pendiente.
- **Datos de entrada:** usuario `estudiante_a` reporta `Publicacion B1 aislamiento` desde una cuenta con acceso al Curso B (`estudiante_b` la reporta si A no tiene acceso). Usar el motivo `Contenido inapropiado de prueba`.
- **Pasos:**
  1. Iniciar sesión como `estudiante_b`.
  2. Reportar `Publicacion B1 aislamiento` con el motivo indicado.
  3. Iniciar sesión como `admin` y abrir `/local/chuspasocial/moderation.php`.
- **Resultado esperado:** el reporte aparece en el panel con estado `STATUS_PENDING` (valor 0), el motivo exacto y el autor del reporte.

### SOC-REG-08

- **Tipo:** Borde
- **Escenario:** Un mismo usuario reporta dos veces la misma publicación.
- **Datos de entrada:** usuario `estudiante_b`, publicación `Publicacion B1 aislamiento`, 2 reportes consecutivos.
- **Pasos:**
  1. Iniciar sesión como `estudiante_b`.
  2. Reportar la publicación (si ya la reportó en SOC-REG-07, usar el reporte existente como primer intento).
  3. Intentar reportarla de nuevo.
  4. Revisar el panel de moderación como `admin`.
- **Resultado esperado:** el sistema impide el duplicado o lo muestra como un solo reporte. No se crean dos reportes pendientes idénticos del mismo usuario.

### SOC-REG-09

- **Tipo:** Válido
- **Escenario:** Moderar una publicación la oculta en el muro del curso.
- **Datos de entrada:** usuario `docente1`, publicación `Publicacion A2 moderable`, acción de ocultar o moderar.
- **Pasos:**
  1. Como `estudiante_a`, confirmar que `Publicacion A2 moderable` es visible en el muro del Curso A.
  2. Como `docente1`, moderar la publicación desde el panel.
  3. Como `estudiante_a`, recargar el muro del Curso A.
- **Resultado esperado:** `Publicacion A2 moderable` ya no aparece en el muro del curso para `estudiante_a`.

### SOC-REG-10

- **Tipo:** Válido
- **Escenario:** La publicación moderada también desaparece del muro general.
- **Datos de entrada:** usuario `estudiante_a`, URL `/local/chuspasocial/index.php`, publicación `Publicacion A2 moderable` ya moderada en SOC-REG-09.
- **Pasos:**
  1. Iniciar sesión como `estudiante_a`.
  2. Abrir el muro general.
  3. Buscar `Publicacion A2 moderable` en el listado (recorrer todas las páginas).
- **Resultado esperado:** la publicación no aparece en ninguna página del muro general.

### SOC-REG-11

- **Tipo:** Válido
- **Escenario:** La publicación moderada desaparece del perfil del autor y de la búsqueda.
- **Datos de entrada:** usuario `estudiante_a`, texto de búsqueda `Publicacion A2 moderable`.
- **Pasos:**
  1. Iniciar sesión como `estudiante_a` y abrir su perfil.
  2. Buscar `Publicacion A2 moderable` entre sus publicaciones.
  3. Usar el buscador del plugin con el texto indicado.
  4. Repetir la búsqueda como `docente1`.
- **Resultado esperado:** la publicación no aparece en el perfil, ni en los resultados de búsqueda de `estudiante_a` ni de `docente1` (salvo que la moderación defina una vista especial para moderadores, en cuyo caso debe estar marcada como oculta).

### SOC-REG-12

- **Tipo:** Borde
- **Escenario:** Acceso directo por ID a una publicación moderada.
- **Datos de entrada:** usuario `estudiante_a`, URL o petición de detalle de la publicación `Publicacion A2 moderable` (usar el ID real de la tabla del plugin).
- **Pasos:**
  1. Obtener el ID de la publicación desde la base de datos (`SELECT id FROM {tabla_posts} WHERE message LIKE '%A2 moderable%';`, ajustando el nombre real de tabla y columna).
  2. Iniciar sesión como `estudiante_a`.
  3. Intentar abrir o consultar la publicación por su ID (URL o llamada externa).
- **Resultado esperado:** el sistema responde como no encontrada o sin permisos. No se devuelve el contenido de la publicación moderada.

### SOC-REG-13

- **Tipo:** Válido
- **Escenario:** Cambio de estado de un reporte por el moderador.
- **Datos de entrada:** usuario `admin`, reporte creado en SOC-REG-07, estados `STATUS_PENDING` (0) a `STATUS_ACTIONED` (3) y otro reporte a `STATUS_DISMISSED` (2).
- **Pasos:**
  1. Iniciar sesión como `admin` y abrir `/local/chuspasocial/moderation.php`.
  2. Marcar el reporte de SOC-REG-07 como resuelto.
  3. Crear un segundo reporte (como `estudiante_b`, sobre otra publicación) y marcarlo como descartado.
  4. Recargar el panel y filtrar por estado, si existe filtro.
- **Resultado esperado:** cada reporte conserva su nuevo estado tras recargar. Los reportes resueltos y descartados no aparecen como pendientes.

### SOC-REG-14

- **Tipo:** Inválido
- **Escenario:** El invitado intenta publicar y reportar.
- **Datos de entrada:** usuario `invitado`, URLs `/local/chuspasocial/index.php` y `/local/chuspasocial/course.php?id=<CURSO_A_ID>`.
- **Pasos:**
  1. Iniciar sesión como invitado.
  2. Abrir el muro general y el del Curso A.
  3. Intentar publicar `Intento invitado` y reportar cualquier publicación visible.
- **Resultado esperado:** el invitado no puede publicar ni reportar. No se crea ninguna publicación ni reporte en la base de datos.

## 4. Plantilla de registro de resultados

| ID         | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| ---------- | -------------- | ----------------------------- | --------- | ------- |
| SOC-REG-01 |                |                               |           |         |
| SOC-REG-02 |                |                               |           |         |
| SOC-REG-03 |                |                               |           |         |
| SOC-REG-04 |                |                               |           |         |
| SOC-REG-05 |                |                               |           |         |
| SOC-REG-06 |                |                               |           |         |
| SOC-REG-07 |                |                               |           |         |
| SOC-REG-08 |                |                               |           |         |
| SOC-REG-09 |                |                               |           |         |
| SOC-REG-10 |                |                               |           |         |
| SOC-REG-11 |                |                               |           |         |
| SOC-REG-12 |                |                               |           |         |
| SOC-REG-13 |                |                               |           |         |
| SOC-REG-14 |                |                               |           |         |
