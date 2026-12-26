# Ejecución de pruebas manuales de configuración administrativa y permisos por rol

## Datos generales

- Issue de ejecución: #1587.
- Issue de planificación: #1360.
- Plan: [`tests/casos/funcionales/configuracion-y-permisos-roles.md`](../../tests/casos/funcionales/configuracion-y-permisos-roles.md).
- Rama: `test/ejecucion-configuracion-y-permisos-roles`.
- Fecha de ejecución: 2026-12-25.
- Commit probado: `e555b43245f97364ed932dea7bdca06c8cabaec7`.

## Entorno de pruebas

- Sistema operativo: Windows 11 Pro 10.0.26300.
- Moodle: 4.5.17+ (Build: 20261215).
- PHP: 8.3.33.
- Base de datos: MariaDB 10.11.10.
- Navegador: Chrome 159.0.8154.113.
- Servidor web: Apache 2.4.68.
- URL local: `http://localhost:8081`.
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
| SOC-CFG-01 | La página de ajustes abre con cinco ajustes y sus valores por defecto: Moneda BOB, Habilitar el mercado marcado, Publicaciones por página 20, Longitud máxima 2000 y Número máximo de imágenes 4. | Pasa | [Captura][e01a], [Salida][e01b] | — |
| SOC-CFG-02 | Con el ajuste desmarcado, `marketplace.php` muestra solo «El marketplace está deshabilitado.», sin botón Publicar libro, pestañas ni anuncios. | Pasa | [Captura][e02a], [Salida][e02b] | — |
| SOC-CFG-03 | Desaparece el enlace Libros; `listing.php?id=1` y `listing_edit.php` muestran el error «El marketplace está deshabilitado.». Al volver a marcar el ajuste, el enlace y el anuncio vuelven a verse. | Pasa | [Captura a][e03a], [Captura b][e03b], [Captura c][e03c], [Captura d][e03d], [Salida][e03e] | — |
| SOC-CFG-04 | El docente ve «Error de sección» y ningún ajuste de ChuspaSocial. | Pasa | [Captura][e04a], [Salida][e04b] | — |
| SOC-CFG-05 | Los ajustes muestran «Error de sección» y la moderación «Lo sentimos, pero no tiene los permisos para hacer esto (Moderar publicaciones y comentarios).». | Pasa | [Captura a][e05a], [Captura b][e05b], [Salida][e05c] | — |
| SOC-CFG-06 | El invitado no ve los enlaces del plugin. El muro, el marketplace y la moderación muestran el error de permisos de cada uno, y los ajustes «Error de sección». | Pasa | [Captura a][e06a], [Captura b][e06b], [Captura c][e06c], [Captura d][e06d], [Captura e][e06e], [Salida][e06f] | — |
| SOC-CFG-07 | El administrador ve el encabezado «Reportes abiertos» y el aviso «Nada que mostrar». | Pasa | [Captura][e07a], [Salida][e07b] | — |
| SOC-CFG-08 | El docente ve «Lo sentimos, pero no tiene los permisos para hacer esto (Moderar publicaciones y comentarios).». | Pasa | [Captura][e08a], [Salida][e08b] | — |
| SOC-CFG-09 | Con el rol Gestor de sistema el docente entra a la moderación, pero los ajustes siguen en «Error de sección». Al quitarle el rol pierde también la moderación. | Pasa | [Captura a][e09a], [Captura b][e09b], [Captura c][e09c], [Captura d][e09d], [Salida][e09e] | — |
| SOC-CFG-10 | El muro general no carga: `core\external\exporter::export(): Argument #1 ($output) must be of type renderer_base, core\output\bootstrap_renderer given … index.php on line 108`. El muro del curso carga sin el formulario, como se esperaba. | Falla | [Captura a][e10a], [Captura b][e10b], [Captura c][e10c], [Salida][e10d] | #1659 |
| SOC-CFG-11 | El muro general falla con la misma excepción que SOC-CFG-10. El muro del curso conserva el formulario y, al restaurar el permiso, el muro general vuelve a cargar con su formulario. | Falla | [Captura a][e11a], [Captura b][e11b], [Captura c][e11c], [Captura d][e11d], [Salida][e11e] | #1659 |
| SOC-CFG-12 | El enlace ChuspaSocial sigue visible, `index.php` muestra el error (Ver ChuspaSocial) y el enlace Muro desaparece del curso. En el paso 4, `profile.php` sin `id` muestra «Un parámetro necesario (id) faltaba» en lugar del error de permisos. | Falla | [Captura a][e12a], [Captura b][e12b], [Captura c][e12c], [Captura d][e12d], [Captura e][e12e], [Captura f][e12f], [Captura g][e12g], [Salida][e12h] | #1664 |

## Fallos confirmados

### SOC-CFG-10 y SOC-CFG-11: el muro general falla sin permiso de publicar

Cuando el usuario no tiene `local/chuspasocial:post` y ya hay publicaciones, `index.php`
muestra una excepción en lugar del muro. Se repitió con el mismo resultado.

Bug reportado: [#1659](https://github.com/sis-inf/ChuspaSocial/issues/1659).

### SOC-CFG-12: la ruta del perfil del plan no incluye el usuario

`profile.php` exige el parámetro `id` antes de comprobar el permiso. Con `profile.php?id=4`
sí aparece el error de permisos (Ver ChuspaSocial), así que lo que hay que corregir es el
plan y no el control de acceso.

Bug reportado: [#1664](https://github.com/sis-inf/ChuspaSocial/issues/1664).

## Observaciones y limitaciones

- Moodle estaba en español, así que los mensajes del núcleo aparecen traducidos: «Error de sección» es `Section error!`, «Nada que mostrar» es `Nothing to display` y «Lo sentimos, pero no tiene los permisos para hacer esto» es `Sorry, but you do not currently have permissions to do that`.
- Las páginas de error de Moodle responden HTTP 404.
- Los permisos y ajustes cambiados en cada caso se restauraron antes de pasar al siguiente.

## Resumen

| Estado | Cantidad |
| --- | --- |
| Pasa | 9 |
| Falla | 3 |
| Bloqueado | 0 |
| Total | 12 |

## Evidencias generales

- [Datos del entorno](../manuales/evidencias/configuracion-y-permisos-roles/00-entorno.txt)
- [Carpeta de evidencias](../manuales/evidencias/configuracion-y-permisos-roles/)

[e01a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-01.png
[e01b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-01.txt
[e02a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-02.png
[e02b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-02.txt
[e03a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-03-a.png
[e03b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-03-b.png
[e03c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-03-c.png
[e03d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-03-d.png
[e03e]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-03.txt
[e04a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-04.png
[e04b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-04.txt
[e05a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-05-a.png
[e05b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-05-b.png
[e05c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-05.txt
[e06a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06-a.png
[e06b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06-b.png
[e06c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06-c.png
[e06d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06-d.png
[e06e]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06-e.png
[e06f]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-06.txt
[e07a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-07.png
[e07b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-07.txt
[e08a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-08.png
[e08b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-08.txt
[e09a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-09-a.png
[e09b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-09-b.png
[e09c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-09-c.png
[e09d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-09-d.png
[e09e]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-09.txt
[e10a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-10-a.png
[e10b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-10-b.png
[e10c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-10-c.png
[e10d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-10.txt
[e11a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-11-a.png
[e11b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-11-b.png
[e11c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-11-c.png
[e11d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-11-d.png
[e11e]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-11.txt
[e12a]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-a.png
[e12b]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-b.png
[e12c]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-c.png
[e12d]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-d.png
[e12e]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-e.png
[e12f]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-f.png
[e12g]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12-g.png
[e12h]: ../manuales/evidencias/configuracion-y-permisos-roles/SOC-CFG-12.txt
