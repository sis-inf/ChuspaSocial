# Ejecución de pruebas manuales de eventos de auditoría y hooks de Dashboard

## Datos generales

- Issue de ejecución: #1590.
- Issue de planificación: #1362.
- Plan: [`tests/casos/funcionales/eventos-y-hooks-moodle.md`](../../tests/casos/funcionales/eventos-y-hooks-moodle.md).
- Rama: `test/ejecucion-eventos-y-hooks-moodle`.
- Fecha de ejecución: 2026-12-25.
- Commit probado: `e555b43245f97364ed932dea7bdca06c8cabaec7`.

## Entorno de pruebas

- Sistema operativo: Windows 11 Pro 10.0.26300.
- Moodle: 4.5.17+ (Build: 20261215).
- PHP: 8.3.33.
- Base de datos: MariaDB 10.11.10.
- Navegador: Chrome 159.0.8154.113.
- Servidor web: Apache 2.4.68.
- URL local: `http://localhost:8083`.
- Idioma: español.
- Plugin: `local_chuspasocial` 0.1.0 (2026111200).

## Preparación

El plugin se instaló con una copia de `src/` del commit probado (134 archivos, sin
diferencias con el repositorio). No se usó un enlace porque en Windows PHP resuelve la
ruta real y `require_once('../../config.php')` no encuentra el `config.php` de Moodle.

Las cuentas y los cursos se crearon con los nombres que pide el plan. Los pasos de
navegador se hicieron en Chrome con un script que sigue el orden del plan y guarda la
captura y el texto de cada página. La depuración estaba en nivel DESARROLLADOR.

## Resultados de ejecución

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-EVT-01 | El filtro `chuspasocial` devuelve cinco eventos: Comentario creado, Listado creado, Publicación creada, Publicación eliminada y Reacción añadida. | Pasa | [Captura][e01a], [Salida][e01b] | — |
| SOC-EVT-02 | La publicación aparece en el muro y queda un evento «Publicación creada» de Estudiante1 EVT en el contexto Sistema: `The user with id '4' created the post with id '1'.` | Pasa | [Captura a][e02a], [Captura b][e02b], [Salida][e02c] | — |
| SOC-EVT-03 | La publicación aparece en el muro del curso (`ID_POST` = 2) y el evento queda en el contexto `CURSO_EVT_A`. En los registros de `CURSO_EVT_B` no hay ninguna fila de ChuspaSocial. | Pasa | [Captura a][e03a], [Captura b][e03b], [Captura c][e03c], [Salida][e03d] | — |
| SOC-EVT-04 | El anuncio se crea con id 1 y queda el evento «Listado creado». El nombre del evento abre `listing.php?id=1`. | Pasa | [Captura a][e04a], [Captura b][e04b], [Salida][e04c] | — |
| SOC-EVT-05 | Al pulsar Enter el texto se queda en el campo, no se envía ninguna petición del plugin y tras recargar sigue «Aún no hay comentarios.». Entradas «Comentario creado»: 0. | Falla | [Captura a][e05a], [Captura b][e05b], [Salida][e05c] | #1652 |
| SOC-EVT-06 | Al pulsar la estrella el contador sigue en 0, no se envía ninguna petición del plugin y no hay cambios tras recargar. Entradas «Reacción añadida»: 0. | Falla | [Captura a][e06a], [Captura b][e06b], [Salida][e06c] | #1652 |
| SOC-EVT-07 | Los dos servicios responden bien (comentario 1 y `reacted: true`) y quedan los eventos «Comentario creado» y «Reacción añadida» de Docente EVT en `CURSO_EVT_A`. | Pasa | [Captura][e07a], [Salida][e07b] | — |
| SOC-EVT-08 | El servicio devuelve `reacted: false` y la cuenta de «Reacción añadida» no cambia (1 antes y 1 después). | Pasa | [Captura][e08a], [Salida][e08b] | — |
| SOC-EVT-09 | El servicio rechaza el comentario con `invalidparameter` y la cuenta de «Comentario creado» no cambia. | Pasa | [Captura][e09a], [Salida][e09b] | — |
| SOC-EVT-10 | No se pudo generar el evento: ni la publicación ni `post_edit.php` tienen un control para eliminar. Entradas «Publicación eliminada»: 0. El plan ya prevé este caso como bloqueado. | Bloqueado | [Captura a][e10a], [Captura b][e10b], [Captura c][e10c], [Salida][e10d] | — |
| SOC-EVT-11 | El Área personal muestra ChuspaSocial y Libros, los dos enlaces abren su página y el curso muestra Muro, que abre `course.php?id=2`. | Pasa | [Captura a][e11a], [Captura b][e11b], [Captura c][e11c], [Captura d][e11d], [Salida][e11e] | — |
| SOC-EVT-12 | El invitado no ve los enlaces del plugin. Con el mercado desactivado desaparece solo Libros y vuelve al activarlo. | Pasa | [Captura a][e12a], [Captura b][e12b], [Salida][e12c] | — |
| SOC-EVT-13 | Al crear la tarea visible aparece una publicación de Docente EVT con el enlace «Tarea de prueba EVT», que abre la tarea. | Pasa | [Captura a][e13a], [Captura b][e13b], [Captura c][e13c], [Salida][e13d] | — |
| SOC-EVT-14 | La tarea oculta y la página no generan publicaciones: el muro conserva las dos que tenía. | Pasa | [Captura a][e14a], [Captura b][e14b], [Salida][e14c] | — |
| SOC-EVT-15 | Estudiante1 recibe dos notificaciones iguales («Se ha publicado una nueva calificación en CURSO_EVT_A») por una sola calificación. El enlace abre su informe de calificaciones y Estudiante2 no recibe nada. | Falla | [Captura a][e15a], [Captura b][e15b], [Captura c][e15c], [Captura d][e15d], [Captura e][e15e], [Captura f][e15f], [Captura g][e15g], [Salida][e15h] | #1661 |
| SOC-EVT-16 | Con la calificación oculta y cambiada a 18, Estudiante1 recibe una notificación nueva. | Falla | [Captura a][e16a], [Captura b][e16b], [Captura c][e16c], [Salida][e16d] | #1661 |

## Fallos confirmados

### SOC-EVT-05 y SOC-EVT-06: comentar y reaccionar no hace nada en la interfaz

Los módulos `comments` y `reactions` no se inicializan en el muro del curso. El fallo ya
estaba reportado, por eso no se abrió otro issue. Los servicios funcionan (SOC-EVT-07).

Bug reportado: [#1652](https://github.com/sis-inf/ChuspaSocial/issues/1652).

### SOC-EVT-15 y SOC-EVT-16: notificaciones de calificación de más

Moodle dispara `user_graded` para la tarea y para el total del curso, y el observador
notifica los dos. Por eso llega una notificación duplicada y, con la calificación oculta,
llega la del total. Se repitió tres veces con el mismo resultado.

Bug reportado: [#1661](https://github.com/sis-inf/ChuspaSocial/issues/1661).

## Observaciones y limitaciones

- SOC-EVT-10 queda bloqueado porque la interfaz no permite eliminar publicaciones.
- En las capturas del Calificador aparece el aviso `Undefined property: stdClass::$noreplyaddress`. Viene del núcleo de Moodle, porque en esta instalación no se guardó la dirección no-reply del sitio; no es un fallo del plugin.

## Resumen

| Estado | Cantidad |
| --- | --- |
| Pasa | 11 |
| Falla | 4 |
| Bloqueado | 1 |
| Total | 16 |

## Evidencias generales

- [Datos del entorno](../manuales/evidencias/eventos-y-hooks-moodle/00-entorno.txt)
- [Carpeta de evidencias](../manuales/evidencias/eventos-y-hooks-moodle/)

[e01a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-01.png
[e01b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-01.txt
[e02a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-02-a.png
[e02b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-02-b.png
[e02c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-02.txt
[e03a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-03-a.png
[e03b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-03-b.png
[e03c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-03-c.png
[e03d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-03.txt
[e04a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-04-a.png
[e04b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-04-b.png
[e04c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-04.txt
[e05a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-05-a.png
[e05b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-05-b.png
[e05c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-05.txt
[e06a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-06-a.png
[e06b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-06-b.png
[e06c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-06.txt
[e07a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-07.png
[e07b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-07.txt
[e08a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-08.png
[e08b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-08.txt
[e09a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-09.png
[e09b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-09.txt
[e10a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-10-a.png
[e10b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-10-b.png
[e10c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-10-c.png
[e10d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-10.txt
[e11a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-11-a.png
[e11b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-11-b.png
[e11c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-11-c.png
[e11d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-11-d.png
[e11e]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-11.txt
[e12a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-12-a.png
[e12b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-12-b.png
[e12c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-12.txt
[e13a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-13-a.png
[e13b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-13-b.png
[e13c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-13-c.png
[e13d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-13.txt
[e14a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-14-a.png
[e14b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-14-b.png
[e14c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-14.txt
[e15a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-a.png
[e15b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-b.png
[e15c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-c.png
[e15d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-d.png
[e15e]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-e.png
[e15f]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-f.png
[e15g]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15-g.png
[e15h]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-15.txt
[e16a]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-16-a.png
[e16b]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-16-b.png
[e16c]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-16-c.png
[e16d]: ../manuales/evidencias/eventos-y-hooks-moodle/SOC-EVT-16.txt
