# Ejecución del checklist de muro social, comentarios, reacciones y perfiles

## Datos generales

- Issue de ejecución: #1493.
- Issue de planificación: #1367.
- Plan: [`tests/manuales/checklists/checklist-muro-y-social.md`](../../tests/manuales/checklists/checklist-muro-y-social.md).
- Rama: `test/ejecucion-checklist-muro-y-social`.
- Fecha de ejecución: 2026-12-25.
- Commit probado: `e555b43245f97364ed932dea7bdca06c8cabaec7`.

## Entorno de pruebas

- Sistema operativo: Windows 11 Pro 10.0.26300.
- Moodle: 4.5.17+ (Build: 20261215).
- PHP: 8.3.33.
- Base de datos: MariaDB 10.11.10.
- Navegador: Chrome 159.0.8154.113.
- Servidor web: Apache 2.4.68.
- URL local: `http://localhost:8084`.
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
| SOC-CHK-SOC-01 | El muro general abre con el formulario y el mensaje de muro vacío, sin errores de PHP. | Pasa | [Captura][e01a], [Salida][e01b] | — |
| SOC-CHK-SOC-02 | El invitado no ve el enlace. El acceso directo muestra «Lo sentimos, pero no tiene los permisos para hacer esto (Ver ChuspaSocial).». | Pasa | [Captura a][e02a], [Captura b][e02b], [Salida][e02c] | — |
| SOC-CHK-SOC-03 | La publicación aparece una vez con el texto, Estudiante Alfa y la fecha, y sigue después de recargar. | Pasa | [Captura][e03a], [Salida][e03b] | — |
| SOC-CHK-SOC-04 | El formulario muestra «La publicación no puede estar vacía.» y no se crea nada. | Pasa | [Captura][e04a], [Salida][e04b] | — |
| SOC-CHK-SOC-05 | Con solo espacios aparece «La publicación no puede estar vacía.» y no se crea nada. | Pasa | [Captura][e05a], [Salida][e05b] | — |
| SOC-CHK-SOC-06 | Se publica exactamente `A`. | Pasa | [Captura][e06a], [Salida][e06b] | — |
| SOC-CHK-SOC-07 | Se publican los 2000 caracteres completos. | Pasa | [Captura][e07a], [Salida][e07b] | — |
| SOC-CHK-SOC-08 | El formulario rechaza los 2001 caracteres con el texto «Longitud máxima de las publicaciones» y no se crea la publicación. | Pasa | [Captura][e08a], [Salida][e08b] | — |
| SOC-CHK-SOC-09 | Se crea la publicación con el texto, pero sin la imagen y sin ningún mensaje de error. | Falla | [Captura a][e09a], [Captura b][e09b], [Salida][e09c] | #1660 |
| SOC-CHK-SOC-10 | Se crea la publicación con el texto, pero sin ninguna de las cuatro imágenes. | Falla | [Captura a][e10a], [Captura b][e10b], [Salida][e10c] | #1660 |
| SOC-CHK-SOC-11 | Con cuatro imágenes desaparece el botón para agregar y no se puede adjuntar la quinta. No se crea ninguna publicación con cinco. | Pasa | [Captura][e11a], [Salida][e11b] | — |
| SOC-CHK-SOC-12 | El selector acepta `soc1367-invalido.txt` sin error y lo deja en el campo de imágenes. El rechazo aparece recién al pulsar Publicar. | Falla | [Captura a][e12a], [Captura b][e12b], [Salida][e12c] | #1662 |
| SOC-CHK-SOC-13 | La publicación aparece en el muro del curso A, con Estudiante Alfa como autor, y sigue después de recargar. | Pasa | [Captura][e13a], [Salida][e13b] | — |
| SOC-CHK-SOC-14 | Moodle redirige a «Opciones de matriculación» con «No se puede auto matricular en este curso.». No se ven publicaciones ni formulario. | Pasa | [Captura][e14a], [Salida][e14b] | — |
| SOC-CHK-SOC-15 | Alfa y Beta ven solo las publicaciones de su curso, también en el muro general y en el perfil del otro. El docente ve los dos muros. | Pasa | [Captura a][e15a], [Captura b][e15b], [Captura c][e15c], [Captura d][e15d], [Captura e][e15e], [Captura f][e15f], [Salida][e15g] | — |
| SOC-CHK-SOC-16 | La publicación conserva el texto con el hashtag, pero no muestra la etiqueta elegida en el formulario. | Falla | [Captura a][e16a], [Captura b][e16b], [Salida][e16c] | #1663 |
| SOC-CHK-SOC-17 | No hay ninguna etiqueta que pulsar y `tag.php?tag=soc1367literatura` muestra «Aún no hay publicaciones», porque las etiquetas no se guardan. | Bloqueado | [Captura a][e17a], [Captura b][e17b], [Salida][e17c] | #1663 |
| SOC-CHK-SOC-18 | `tag.php?tag=soc1367inexistente` muestra «Aún no hay publicaciones», sin errores. | Pasa | [Captura][e18a], [Salida][e18b] | — |
| SOC-CHK-SOC-19 | Los tres usuarios ven `tag.php?tag=soc1367cursos` vacío porque las etiquetas no se guardan, así que no se puede comprobar el filtro por curso. | Bloqueado | [Captura a][e19a], [Captura b][e19b], [Captura c][e19c], [Salida][e19d] | #1663 |
| SOC-CHK-SOC-20 | Al pulsar Enter el comentario se queda en el campo, no se envía ninguna petición y no aparece tras recargar. | Falla | [Captura a][e20a], [Captura b][e20b], [Salida][e20c] | #1652 |
| SOC-CHK-SOC-21 | No se agrega ningún comentario, pero tampoco se envían los comentarios válidos (caso 20), así que no se puede comprobar la validación. | Bloqueado | [Captura][e21a], [Salida][e21b] | #1652 |
| SOC-CHK-SOC-22 | Igual que el caso 21, con cinco espacios. | Bloqueado | [Captura][e22a], [Salida][e22b] | #1652 |
| SOC-CHK-SOC-23 | No se pudo crear ninguno de los dos comentarios, así que no se puede comprobar el orden. | Bloqueado | [Captura][e23a], [Salida][e23b] | #1652 |
| SOC-CHK-SOC-24 | Al pulsar la estrella el contador sigue en 0 y `aria-pressed` en `false`, también después de recargar. | Falla | [Captura a][e24a], [Captura b][e24b], [Salida][e24c] | #1652 |
| SOC-CHK-SOC-25 | No hay una reacción que retirar porque el caso 24 falló. | Bloqueado | [Captura][e25a], [Salida][e25b] | #1652 |
| SOC-CHK-SOC-26 | Ni Alfa ni el docente pueden reaccionar; el contador sigue en 0. | Bloqueado | [Captura a][e26a], [Captura b][e26b], [Salida][e26c] | #1652 |
| SOC-CHK-SOC-27 | El perfil de Beta no tiene ningún control para seguir. Seguidores y seguidos siguen en 0. | Falla | [Captura a][e27a], [Captura b][e27b], [Captura c][e27c], [Salida][e27d] | #1654 |
| SOC-CHK-SOC-28 | No existe el seguimiento del caso 27, así que no hay nada que dejar de seguir. | Bloqueado | [Captura][e28a], [Salida][e28b] | #1654 |
| SOC-CHK-SOC-29 | No se puede seguir a Beta, así que no llega la notificación. La preferencia «Nuevo seguidor» está activa. | Bloqueado | [Captura a][e29a], [Captura b][e29b], [Salida][e29c] | #1654 |
| SOC-CHK-SOC-30 | El comentario de Alfa no se envía, así que no llega la notificación a Beta. | Bloqueado | [Captura a][e30a], [Captura b][e30b], [Captura c][e30c], [Salida][e30d] | #1652 |
| SOC-CHK-SOC-31 | Muro general, curso A, perfil de Beta y etiqueta se ven bien a 1366 x 768: sin desplazamiento horizontal y sin errores que impidan usarlos. Bloqueada la revisión de imágenes, etiquetas y comentarios. Ver observaciones. | Pasa | [Captura a][e31a], [Captura b][e31b], [Captura c][e31c], [Captura d][e31d], [Captura e][e31e], [Captura f][e31f], [Salida][e31g] | — |
| SOC-CHK-SOC-32 | Las mismas pantallas se adaptan a 360 x 800, sin desplazamiento horizontal ni controles superpuestos. Bloqueada la revisión de imágenes, etiquetas y comentarios. Ver observaciones. | Pasa | [Captura a][e32a], [Captura b][e32b], [Captura c][e32c], [Captura d][e32d], [Captura e][e32e], [Captura f][e32f], [Salida][e32g] | — |

## Fallos confirmados

### SOC-CHK-SOC-09 y SOC-CHK-SOC-10: las imágenes no se guardan

Las imágenes adjuntas se pierden al crear la publicación.

Bug reportado: [#1660](https://github.com/sis-inf/ChuspaSocial/issues/1660).

### SOC-CHK-SOC-12: el selector acepta un archivo TXT

Los tipos de archivo del formulario están escritos sin punto y Moodle no filtra la subida.

Bug reportado: [#1662](https://github.com/sis-inf/ChuspaSocial/issues/1662).

### SOC-CHK-SOC-16: las etiquetas no se guardan

La etiqueta elegida en el formulario no queda asociada a la publicación. Bloquea los
casos 17 y 19.

Bug reportado: [#1663](https://github.com/sis-inf/ChuspaSocial/issues/1663).

### SOC-CHK-SOC-20 y SOC-CHK-SOC-24: comentar y reaccionar no hace nada

Los módulos `comments` y `reactions` no se inicializan. Ya estaba reportado. Bloquea los
casos 21, 22, 23, 25, 26 y 30.

Bug reportado: [#1652](https://github.com/sis-inf/ChuspaSocial/issues/1652).

### SOC-CHK-SOC-27: no hay control para seguir a un usuario

Ya estaba reportado. Bloquea los casos 28 y 29.

Bug reportado: [#1654](https://github.com/sis-inf/ChuspaSocial/issues/1654).

### Hallazgo adicional: el perfil se desborda con un texto largo

El checklist pide revisar el perfil de Beta, que se ve bien. En el perfil de Alfa, que
tiene la publicación de 2000 caracteres del caso 07, la página llega a 19634 px de ancho
en escritorio y a 18868 px en móvil.

Bug reportado: [#1665](https://github.com/sis-inf/ChuspaSocial/issues/1665).

## Observaciones y limitaciones

- El perfil muestra `Undefined property: stdClass::$format` en `profile.php` línea 139 por cada publicación. Ya está reportado en #1653.
- Los casos 21 a 23, 25, 26 y 28 a 30 se intentaron igual; la evidencia muestra hasta dónde se pudo llegar.
- El checklist completo se ejecutó dos veces, con los mismos resultados. El caso 12 se ejecutó aparte, otras dos veces, para comprobar también la respuesta al publicar.

## Resumen

| Estado | Cantidad |
| --- | --- |
| Pasa | 15 |
| Falla | 7 |
| Bloqueado | 10 |
| Total | 32 |

## Evidencias generales

- [Datos del entorno](../manuales/evidencias/checklist-muro-y-social/00-entorno.txt)
- [Carpeta de evidencias](../manuales/evidencias/checklist-muro-y-social/)

[e01a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-01.png
[e01b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-01.txt
[e02a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-02-a.png
[e02b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-02-b.png
[e02c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-02.txt
[e03a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-03.png
[e03b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-03.txt
[e04a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-04.png
[e04b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-04.txt
[e05a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-05.png
[e05b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-05.txt
[e06a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-06.png
[e06b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-06.txt
[e07a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-07.png
[e07b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-07.txt
[e08a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-08.png
[e08b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-08.txt
[e09a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-09-a.png
[e09b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-09-b.png
[e09c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-09.txt
[e10a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-10-a.png
[e10b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-10-b.png
[e10c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-10.txt
[e11a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-11.png
[e11b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-11.txt
[e12a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-12-a.png
[e12b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-12-b.png
[e12c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-12.txt
[e13a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-13.png
[e13b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-13.txt
[e14a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-14.png
[e14b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-14.txt
[e15a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-a.png
[e15b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-b.png
[e15c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-c.png
[e15d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-d.png
[e15e]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-e.png
[e15f]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15-f.png
[e15g]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-15.txt
[e16a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-16-a.png
[e16b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-16-b.png
[e16c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-16.txt
[e17a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-17-a.png
[e17b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-17-b.png
[e17c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-17.txt
[e18a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-18.png
[e18b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-18.txt
[e19a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-19-a.png
[e19b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-19-b.png
[e19c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-19-c.png
[e19d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-19.txt
[e20a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-20-a.png
[e20b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-20-b.png
[e20c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-20.txt
[e21a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-21.png
[e21b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-21.txt
[e22a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-22.png
[e22b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-22.txt
[e23a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-23.png
[e23b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-23.txt
[e24a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-24-a.png
[e24b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-24-b.png
[e24c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-24.txt
[e25a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-25.png
[e25b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-25.txt
[e26a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-26-a.png
[e26b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-26-b.png
[e26c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-26.txt
[e27a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-27-a.png
[e27b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-27-b.png
[e27c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-27-c.png
[e27d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-27.txt
[e28a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-28.png
[e28b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-28.txt
[e29a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-29-a.png
[e29b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-29-b.png
[e29c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-29.txt
[e30a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-30-a.png
[e30b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-30-b.png
[e30c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-30-c.png
[e30d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-30.txt
[e31a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-a.png
[e31b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-b.png
[e31c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-c.png
[e31d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-d.png
[e31e]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-e.png
[e31f]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31-f.png
[e31g]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-31.txt
[e32a]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-a.png
[e32b]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-b.png
[e32c]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-c.png
[e32d]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-d.png
[e32e]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-e.png
[e32f]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32-f.png
[e32g]: ../manuales/evidencias/checklist-muro-y-social/SOC-CHK-SOC-32.txt
