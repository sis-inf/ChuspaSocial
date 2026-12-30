# Plan de pruebas manuales: eventos de auditoría y hooks de Dashboard en Moodle

## 1. Objetivo y alcance

### 1.1. Objetivo

Planificar las pruebas manuales del rastro que deja ChuspaSocial en Moodle: los eventos de auditoría que registra, los
enlaces que agrega a la navegación (visibles desde el Dashboard) y los observadores que reaccionan a la actividad de
los cursos, basadas en el comportamiento vigente en `dev`.

### 1.2. Archivos revisados

- `src/classes/event/post_created.php`, `post_deleted.php`, `comment_created.php`, `reaction_added.php` y
  `listing_created.php`: los cinco eventos del plugin.
- `src/classes/local/post_service.php`, `comment_service.php`, `reaction_service.php` y `listing_service.php`: dónde
  se dispara cada evento y con qué contexto.
- `src/db/events.php` y `src/classes/local/observer.php`: observadores de `\core\event\user_graded` y
  `\core\event\course_module_created`.
- `src/db/hooks.php` y `src/classes/local/hook_callbacks.php`: enlaces **ChuspaSocial** y **Libros** de la navegación
  principal.
- `src/lib.php`: enlace **Muro** de la navegación del curso.

### 1.3. Funcionalidades incluidas

- Los cinco eventos en **Administración del sitio → Informes → Lista de eventos** y en **Administración del sitio →
  Informes → Registros** (`/report/log/index.php`).
- Enlaces del plugin en la navegación principal (Dashboard `/my/`) y en la del curso, para estudiante e invitado.
- Observador `assign_created`: publicación automática en el muro del curso al crear una tarea.
- Observador `user_graded`: notificación privada al estudiante al publicarse su calificación.

### 1.4. Fuera del alcance

- El contenido de los muros, el marketplace y la moderación (tienen sus propias suites).
- Otros eventos del núcleo de Moodle y la configuración de los registros (almacenes de registros).
- Pruebas automatizadas (PHPUnit y Behat).

### 1.5. Comportamientos de `dev` a tener en cuenta

| Evento | Se dispara en | Contexto | Nombre en el registro (es / en) |
| --- | --- | --- | --- |
| `post_created` | `post_service::create_post()` (formularios de `index.php` y `course.php`) | Sistema o curso | Publicación creada / Post created |
| `post_deleted` | `post_service::delete_post()` | Sistema o curso | Publicación eliminada / Post deleted |
| `comment_created` | `comment_service::add_comment()` (servicio `local_chuspasocial_add_comment`) | Sistema o curso | Comentario creado / Comment created |
| `reaction_added` | `reaction_service::toggle()` al agregar (servicio `local_chuspasocial_toggle_reaction`) | Sistema o curso | Reacción añadida / Reaction added |
| `listing_created` | `listing_service::create_listing()` (**Publicar libro**) | Sistema | Listado creado / Book listing created |

- `delete_post()` no se llama desde ninguna página ni servicio web: `post_deleted` no se puede generar desde la
  interfaz.
- Los módulos JavaScript `local_chuspasocial/comments` y `local_chuspasocial/reactions` no se inicializan en ninguna
  página (`index.php` solo carga `report` y `wall`). En `dev` se espera que Enter en el campo de comentario y el clic
  en la estrella no hagan nada (SOC-EVT-05 y SOC-EVT-06: Falla y bug). Los casos SOC-EVT-07 a SOC-EVT-09 llaman al
  servicio desde la consola del navegador, para separar un fallo de la interfaz de un fallo del evento.
- `index.php` crea `post_exporter` sin los datos relacionados `reactions` y `hasreacted` que el exportador exige, así
  que, en cuanto el feed general (muro general o cursos del usuario) tiene publicaciones, la página falla con
  `Exporter class is missing required related data`. Por eso los casos de comentario y reacción usan una publicación
  del muro del curso (`course.php`, que sí pasa esos datos) y los IDs se toman de la descripción del registro.
- Quitar una reacción (segundo clic) no dispara ningún evento.
- El enlace **ChuspaSocial** aparece para cualquier usuario autenticado que no sea invitado; **Libros**, solo si
  `enablemarketplace` está activo y el usuario tiene `local/chuspasocial:viewmarketplace`.
- El observador de tareas solo publica si el módulo es `assign` y está visible, y una sola vez por tarea.
- El observador de calificaciones solo notifica si la calificación final no es nula y no está oculta.

## 2. Entorno y precondiciones

### 2.1. Entorno requerido

- Plataforma: Moodle 4.5 LTS.
- PHP: versión 8.1, 8.2 u 8.3.
- Base de datos: MariaDB o PostgreSQL.
- Ubicación del plugin: `moodle/local/chuspasocial`.
- JavaScript: modo desarrollador habilitado o archivos AMD compilados.
- Plugin `local_chuspasocial` instalado, con el marketplace habilitado.
- Registro estándar activo (**Administración del sitio → Plugins → Almacenes de registros → Registro estándar**).
- Acceso de invitados activado (**Botón de acceso como invitado = Mostrar**).
- Notificaciones de Moodle habilitadas.

### 2.2. Cuentas de prueba

| Usuario | Nombre de usuario propuesto | Función |
| --- | --- | --- |
| Administrador | `admin` | Consulta los registros y la lista de eventos. |
| Docente | `docente_evt` | Rol **Profesor** en `CURSO_EVT_A`; crea tareas, califica y llama a los servicios en SOC-EVT-07 a SOC-EVT-09. |
| Estudiante 1 | `estudiante_evt1` | Rol **Estudiante** en `CURSO_EVT_A`; publica, comenta y reacciona. |
| Estudiante 2 | `estudiante_evt2` | Rol **Estudiante** en `CURSO_EVT_B`; comprueba que no recibe notificaciones ajenas. |
| Invitado | Botón **Acceder como invitado** | Sin cuenta. |

### 2.3. Datos de prueba

- Crear los cursos `CURSO_EVT_A` y `CURSO_EVT_B` y matricular las cuentas como indica la tabla anterior.
- Anotar el ID de usuario de `estudiante_evt1` (`ID_EST1`), visible en la URL de su perfil, y el ID de
  `CURSO_EVT_A` (`ID_CURSO_A`), visible en la URL `course/view.php?id=...`.
- Para leer un registro: abrir `/report/log/index.php?id=1`, elegir el sitio o `CURSO_EVT_A` en el primer
  desplegable, dejar el resto en «Todos» y pulsar **Conseguir estos registros**. Las entradas más recientes aparecen
  arriba.

### 2.4. Llamadas a los servicios desde la consola del navegador

Con la sesión iniciada en `/local/chuspasocial/course.php?id=ID_CURSO_A`, abrir la consola de desarrollo (F12) y
pegar, cambiando `ID_POST` por el ID real de la publicación de curso de SOC-EVT-03:

```js
require(['core/ajax'], (Ajax) => Ajax.call([{
    methodname: 'local_chuspasocial_add_comment',
    args: {postid: ID_POST, content: 'Comentario desde la consola'},
}])[0].then(console.log, console.error));
```

```js
require(['core/ajax'], (Ajax) => Ajax.call([{
    methodname: 'local_chuspasocial_toggle_reaction',
    args: {postid: ID_POST},
}])[0].then(console.log, console.error));
```

## 3. Casos de prueba

### SOC-EVT-01. Eventos del plugin en la lista de eventos

**Tipo:** Válido.

**Escenario:** Moodle reconoce los cinco eventos de ChuspaSocial.

**Datos de entrada concretos:**

- Usuario: `admin`.
- Ruta: `/report/eventlist/index.php`; texto de filtro `chuspasocial`.

**Pasos de ejecución:**

1. Iniciar sesión con `admin` y abrir **Administración del sitio → Informes → Lista de eventos**.
2. Escribir `chuspasocial` en el filtro y pulsar **Filtrar**.

**Resultado esperado verificable:**
Aparecen cinco eventos del componente ChuspaSocial: `Publicación creada`, `Publicación eliminada`, `Comentario
creado`, `Reacción añadida` y `Listado creado`. Todos con nivel educativo **Participando**; CRUD `create` (o su
traducción), salvo `Publicación eliminada`, que es `delete` (o su traducción).

### SOC-EVT-02. `post_created` en el muro general

**Tipo:** Válido.

**Escenario:** publicar en el muro general deja un evento en el contexto del sistema.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- Ruta: `/local/chuspasocial/index.php`, con el muro general todavía vacío.
- Contenido: `Prueba de evento en el muro general`.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_evt1`, abrir la ruta, escribir el contenido y enviar el formulario.
2. Anotar lo que muestra la página después de enviar.
3. Con `admin`, abrir los registros del sitio y anotar el ID de la publicación que aparece en la descripción
   (`ID_POST_GENERAL`).

**Resultado esperado verificable:**

- Paso 2: el muro general muestra la publicación nueva. En `dev` se espera en cambio el error
  `Exporter class is missing required related data` (sección 1.5): registrar Falla y bug, sin que eso invalide el
  paso 3.
- Paso 3: hay una entrada de `estudiante_evt1` con contexto **Sistema**, componente ChuspaSocial, nombre
  `Publicación creada` y descripción `The user with id 'ID_EST1' created the post with id 'ID_POST_GENERAL'.`

### SOC-EVT-03. `post_created` en el muro de un curso

**Tipo:** Válido.

**Escenario:** una publicación de curso se registra en el contexto del curso.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- Ruta: `/local/chuspasocial/course.php?id=ID_CURSO_A`, a la que se llega con el enlace **Muro** del curso.
- Contenido: `Prueba de evento en el muro del curso`.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, entrar a `CURSO_EVT_A`, pulsar **Muro** (en el menú **Más** de la navegación del curso),
   escribir el contenido y enviar.
2. Con `admin`, abrir los registros eligiendo `CURSO_EVT_A` en el primer desplegable y anotar el ID de la
   publicación que aparece en la descripción (`ID_POST`).
3. Repetir la consulta eligiendo `CURSO_EVT_B`.

**Resultado esperado verificable:**

- Paso 1: la publicación aparece en el muro del curso.
- Paso 2: hay una entrada `Publicación creada` de `estudiante_evt1` con contexto **Curso: CURSO_EVT_A**.
- Paso 3: esa entrada no aparece.

### SOC-EVT-04. `listing_created` al publicar un libro

**Tipo:** Válido.

**Escenario:** crear un anuncio en el marketplace deja un evento con enlace al anuncio.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- **Título:** `Física Básica I`; **Autor:** `Serway`; **Precio:** `30`.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, abrir `/local/chuspasocial/marketplace.php`, pulsar **Publicar libro**, completar los datos y
   guardar. Anotar el `id` de la URL `listing.php?id=...` (`ID_ANUNCIO`).
2. Con `admin`, abrir los registros del sitio.
3. Pulsar el enlace de la columna **Nombre del evento** de esa entrada.

**Resultado esperado verificable:**

- Hay una entrada `Listado creado` con contexto **Sistema** y descripción
  `The user with id 'ID_EST1' created the listing with id 'ID_ANUNCIO'.`
- El enlace abre `/local/chuspasocial/listing.php?id=ID_ANUNCIO`.

### SOC-EVT-05. Comentario desde la interfaz

**Tipo:** Válido.

**Escenario:** escribir un comentario y pulsar Enter lo guarda sin recargar y deja el evento `comment_created`.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- Publicación `ID_POST` de SOC-EVT-03; comentario `Comentario desde la interfaz`.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, abrir `/local/chuspasocial/course.php?id=ID_CURSO_A`.
2. En el campo **Escribir un comentario** de la publicación `ID_POST`, escribir el comentario y pulsar Enter.
3. Recargar la página.
4. Con `admin`, abrir los registros de `CURSO_EVT_A`.

**Resultado esperado verificable:**

- Paso 2: el comentario aparece bajo la publicación y el campo queda vacío.
- Paso 3: el comentario sigue ahí.
- Paso 4: hay una entrada `Comentario creado` cuya descripción termina en `on the post with id 'ID_POST'.`
- En `dev` se espera que Enter no haga nada, porque `comments.js` no se inicializa (sección 1.5): en ese caso
  registrar Falla y abrir un bug.

### SOC-EVT-06. Reacción desde la interfaz

**Tipo:** Válido.

**Escenario:** pulsar la estrella de una publicación agrega la reacción y deja el evento `reaction_added`.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- Publicación `ID_POST` de SOC-EVT-03, sin reacciones previas.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, abrir `/local/chuspasocial/course.php?id=ID_CURSO_A` y anotar el contador de la estrella
   de `ID_POST`.
2. Pulsar la estrella y recargar la página.
3. Con `admin`, abrir los registros de `CURSO_EVT_A`.

**Resultado esperado verificable:**

- Paso 2: el contador sube en 1 y se mantiene tras recargar.
- Paso 3: hay una entrada `Reacción añadida` de `estudiante_evt1` con contexto **Curso: CURSO_EVT_A**.
- En `dev` se espera que el clic no haga nada, porque `reactions.js` no se inicializa (sección 1.5): en ese caso
  registrar Falla y abrir un bug.

### SOC-EVT-07. Comentario y reacción llamando al servicio

**Tipo:** Borde.

**Escenario:** los eventos se registran aunque la acción no pase por los controles de la página (sección 2.4).

**Datos de entrada concretos:**

- Usuario: `docente_evt` (inscrito en `CURSO_EVT_A`, sin reacciones previas en `ID_POST`).
- Publicación `ID_POST` de SOC-EVT-03.
- Fragmentos de la sección 2.4.

**Pasos de ejecución:**

1. Con `docente_evt`, abrir `/local/chuspasocial/course.php?id=ID_CURSO_A` y la consola del navegador.
2. Ejecutar el fragmento de `local_chuspasocial_add_comment`.
3. Ejecutar el fragmento de `local_chuspasocial_toggle_reaction`.
4. Con `admin`, abrir los registros de `CURSO_EVT_A`.

**Resultado esperado verificable:**

- Paso 2: la consola muestra el comentario creado, con su `id`.
- Paso 3: la consola muestra `reacted: true`.
- Paso 4: hay una entrada `Comentario creado` y otra `Reacción añadida`, las dos de `docente_evt`, con contexto
  **Curso: CURSO_EVT_A**.

### SOC-EVT-08. Quitar una reacción no deja evento

**Tipo:** Borde.

**Escenario:** el segundo toque de la reacción la elimina y no dispara `reaction_added`.

**Datos de entrada concretos:**

- Usuario: `docente_evt`, con la reacción de SOC-EVT-07 ya agregada.

**Pasos de ejecución:**

1. Con `admin`, contar las entradas `Reacción añadida` de `docente_evt` en los registros de `CURSO_EVT_A`.
2. Con `docente_evt`, ejecutar otra vez el fragmento de `local_chuspasocial_toggle_reaction`.
3. Repetir la cuenta del paso 1.

**Resultado esperado verificable:**

- Paso 2: la consola muestra `reacted: false`.
- Paso 3: la cantidad de entradas `Reacción añadida` de `docente_evt` es la misma que en el paso 1.

### SOC-EVT-09. Comentario vacío

**Tipo:** Inválido.

**Escenario:** un comentario formado solo por espacios se rechaza y no deja evento.

**Datos de entrada concretos:**

- Usuario: `docente_evt`, en `/local/chuspasocial/course.php?id=ID_CURSO_A`.
- Fragmento de `local_chuspasocial_add_comment` con `content: '   '`.

**Pasos de ejecución:**

1. Con `admin`, contar las entradas `Comentario creado` de `docente_evt` en los registros de `CURSO_EVT_A`.
2. Con `docente_evt`, ejecutar el fragmento con `content: '   '`.
3. Repetir la cuenta del paso 1.

**Resultado esperado verificable:**

- Paso 2: la consola muestra un error de parámetro inválido (`invalidparameter`) y no se crea el comentario.
- Paso 3: la cantidad no cambia.

### SOC-EVT-10. `post_deleted` desde la interfaz

**Tipo:** Inválido.

**Escenario:** se intenta generar el evento de eliminación desde las pantallas del plugin.

**Datos de entrada concretos:**

- Usuarios: `estudiante_evt1` (autor de `ID_POST`); `admin` solo para los registros.
- Rutas: `/local/chuspasocial/course.php?id=ID_CURSO_A` y `/local/chuspasocial/post_edit.php?id=ID_POST`.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, buscar en la publicación `ID_POST` y en su pantalla de edición un control para eliminarla.
2. Con `admin`, buscar en los registros del sitio y de `CURSO_EVT_A` entradas `Publicación eliminada`.

**Resultado esperado verificable:**
No hay ningún control para eliminar la publicación y no existen entradas `Publicación eliminada`. El caso se registra
como **Bloqueado**, citando que en `dev` `delete_post()` no se llama desde ninguna página ni servicio.

### SOC-EVT-11. Enlaces del plugin en el Dashboard y en el curso

**Tipo:** Válido.

**Escenario:** un estudiante ve los accesos al plugin en la navegación.

**Datos de entrada concretos:**

- Usuario: `estudiante_evt1`.
- Rutas: `/my/` (Dashboard) y la página de `CURSO_EVT_A`.

**Pasos de ejecución:**

1. Con `estudiante_evt1`, abrir `/my/` y revisar la navegación principal.
2. Pulsar **ChuspaSocial** y luego **Libros**.
3. Entrar a `CURSO_EVT_A` y abrir el menú **Más** de la navegación del curso.

**Resultado esperado verificable:**

- Paso 1: aparecen **ChuspaSocial** y **Libros**.
- Paso 2: `/local/chuspasocial/index.php` y `/local/chuspasocial/marketplace.php` cargan sin error. Como el feed
  general ya tiene publicaciones, en `dev` se espera que `index.php` falle (sección 1.5): registrar Falla y bug.
- Paso 3: aparece **Muro**, que abre `/local/chuspasocial/course.php?id=ID_CURSO_A`.

### SOC-EVT-12. Enlaces para el invitado y con el marketplace desactivado

**Tipo:** Inválido.

**Escenario:** el invitado no ve los enlaces del plugin, y sin marketplace desaparece solo **Libros**.

**Datos de entrada concretos:**

- Usuario: **Acceder como invitado**; después `estudiante_evt1`.
- Ajuste: **Habilitar el mercado** desmarcado.

**Pasos de ejecución:**

1. Entrar como invitado y revisar la navegación principal de la portada.
2. Con `admin`, desmarcar **Habilitar el mercado** en `/admin/settings.php?section=local_chuspasocial`.
3. Con `estudiante_evt1`, abrir `/my/` y revisar la navegación principal.
4. Con `admin`, volver a marcar **Habilitar el mercado**.

**Resultado esperado verificable:**

- Paso 1: no aparecen **ChuspaSocial** ni **Libros**.
- Paso 3: aparece **ChuspaSocial**, pero no **Libros**.

### SOC-EVT-13. Observador: publicación automática al crear una tarea

**Tipo:** Válido.

**Escenario:** crear una tarea visible publica un aviso en el muro del curso.

**Datos de entrada concretos:**

- Usuario: `docente_evt`.
- Actividad: **Tarea**, nombre `Tarea de prueba EVT`, visible, en `CURSO_EVT_A`.

**Pasos de ejecución:**

1. Con `docente_evt`, activar la edición en `CURSO_EVT_A` y agregar la tarea con los datos de entrada.
2. Abrir el **Muro** de `CURSO_EVT_A`.
3. Pulsar el enlace de la publicación nueva.

**Resultado esperado verificable:**

- Paso 2: hay una publicación de `docente_evt` cuyo contenido es el enlace `Tarea de prueba EVT`.
- Paso 3: el enlace abre `/mod/assign/view.php?id=...` de esa tarea.

### SOC-EVT-14. Observador: tarea oculta y otro tipo de actividad

**Tipo:** Borde.

**Escenario:** el observador ignora las tareas ocultas y las actividades que no son tareas.

**Datos de entrada concretos:**

- Usuario: `docente_evt`, en `CURSO_EVT_A`.
- Tarea `Tarea oculta EVT` con **Visibilidad = Ocultar a estudiantes**.
- Recurso **Página** `Página EVT`.

**Pasos de ejecución:**

1. Con `docente_evt`, crear la tarea oculta.
2. Crear la página.
3. Abrir el **Muro** de `CURSO_EVT_A`.

**Resultado esperado verificable:**
No hay publicaciones nuevas con `Tarea oculta EVT` ni con `Página EVT`; la última publicación automática sigue siendo
la de SOC-EVT-13.

### SOC-EVT-15. Observador: notificación de calificación publicada

**Tipo:** Válido.

**Escenario:** al calificar visiblemente a un estudiante, solo él recibe la notificación.

**Datos de entrada concretos:**

- Usuario que califica: `docente_evt`.
- Calificación: `15` para `estudiante_evt1` en `Tarea de prueba EVT`, desde **Calificaciones → Calificador** con la
  edición activada.

**Pasos de ejecución:**

1. Con `docente_evt`, poner la calificación y guardar.
2. Con `estudiante_evt1`, abrir las notificaciones (campana).
3. Pulsar la notificación.
4. Con `estudiante_evt2`, abrir las notificaciones.

**Resultado esperado verificable:**

- Paso 2: hay una notificación `Se ha publicado una nueva calificación en CURSO_EVT_A` (con el nombre completo del
  curso).
- Paso 3: abre `/grade/report/user/index.php?id=ID_CURSO_A`.
- Paso 4: `estudiante_evt2` no tiene esa notificación.

### SOC-EVT-16. Observador: calificación oculta

**Tipo:** Inválido.

**Escenario:** una calificación oculta no genera notificación.

**Datos de entrada concretos:**

- Usuario que califica: `docente_evt`.
- Calificación: `18` para `estudiante_evt1` en `Tarea de prueba EVT`, marcada como **Oculto** en el Calificador.

**Pasos de ejecución:**

1. Con `docente_evt`, ocultar la calificación de `estudiante_evt1` y cambiarla a `18`; guardar.
2. Con `estudiante_evt1`, abrir las notificaciones.

**Resultado esperado verificable:**
No llega ninguna notificación nueva de calificación publicada; la única sigue siendo la de SOC-EVT-15.

## 4. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-EVT-01 | | | | |
| SOC-EVT-02 | | | | |
| SOC-EVT-03 | | | | |
| SOC-EVT-04 | | | | |
| SOC-EVT-05 | | | | |
| SOC-EVT-06 | | | | |
| SOC-EVT-07 | | | | |
| SOC-EVT-08 | | | | |
| SOC-EVT-09 | | | | |
| SOC-EVT-10 | | | | |
| SOC-EVT-11 | | | | |
| SOC-EVT-12 | | | | |
| SOC-EVT-13 | | | | |
| SOC-EVT-14 | | | | |
| SOC-EVT-15 | | | | |
| SOC-EVT-16 | | | | |
