# Ejecución de pruebas de rendimiento de la paginación del muro y el marketplace

## Datos generales

- Issue de ejecución: #1501.
- Issue de planificación: #1369.
- Plan: [`tests/casos/no-funcionales/rendimiento/paginacion-feed-y-marketplace.md`](../../tests/casos/no-funcionales/rendimiento/paginacion-feed-y-marketplace.md).
- Rama: `test/ejecucion-paginacion-feed-y-marketplace`.
- Fecha de ejecución: 2026-12-25.
- Commit probado: `e555b43245f97364ed932dea7bdca06c8cabaec7`.

## Entorno de pruebas

- Sistema operativo: Windows 11 Pro 10.0.26300.
- Moodle: 4.5.17+ (Build: 20261215).
- PHP: 8.3.33.
- Base de datos: MariaDB 10.11.10.
- Navegador: Chrome 159.0.8154.113.
- Servidor web: Apache 2.4.68.
- URL local: `http://localhost:8082`.
- Idioma: español.
- Plugin: `local_chuspasocial` 0.1.0 (2026111200).

## Preparación

El plugin se instaló con una copia de `src/` del commit probado (134 archivos, sin
diferencias con el repositorio). No se usó un enlace porque en Windows PHP resuelve la
ruta real y `require_once('../../config.php')` no encuentra el `config.php` de Moodle.

Las cuentas y los cursos se crearon con los nombres que pide el plan. Los pasos de
navegador se hicieron en Chrome con un script que sigue el orden del plan y guarda la
captura y el texto de cada página. La depuración estaba en nivel DESARROLLADOR.

Los datos se cargaron una vez con el script `seed_perf.php` del plan: 46 publicaciones y
46 anuncios. Las mediciones se hicieron sin ninguna otra prueba en marcha.

### Tiempos de SOC-PERF-11

Caché del navegador desactivada, una carga previa y tres mediciones por URL. La columna
muestra la mediana.

| URL | Documento | `Load` |
| --- | --- | --- |
| `index.php?page=0` | 450 ms | 760 ms |
| `index.php?page=2` | 318 ms | 608 ms |
| `marketplace.php?tab=courses&page=0` | 244 ms | 668 ms |
| `marketplace.php?tab=courses&page=2` | 205 ms | 567 ms |

## Resultados de ejecución

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-PERF-01 | 20 publicaciones, de PERF-POST-46 a PERF-POST-27, sin errores. | Pasa | [Captura a][e01a], [Captura b][e01b], [Salida][e01c] | — |
| SOC-PERF-02 | 20 (46–27), 20 (26–07) y 6 (06–01) publicaciones: 46 en total y 46 únicas. | Pasa | [Captura a][e02a], [Captura b][e02b], [Captura c][e02c], [Salida][e02d] | — |
| SOC-PERF-03 | El servicio devuelve 20, 20 y 6 elementos sin repetidos, en 136, 169 y 136 ms. | Pasa | [Salida][e03a] | — |
| SOC-PERF-04 | El servicio devuelve `posts` vacío e `index.php?page=999` muestra «Aún no hay publicaciones», sin errores. | Pasa | [Captura][e04a], [Salida][e04b] | — |
| SOC-PERF-05 | Las tres peticiones se rechazan con `invalidparameter` («Detectado valor de parámetro no válido»), sin datos ni detalles SQL. | Pasa | [Salida][e05a] | — |
| SOC-PERF-06 | 20 (46–27), 20 (26–07) y 6 (06–01) anuncios, 46 únicos. En la última página no hay Siguiente, y Anterior vuelve a 26–07. | Pasa | [Captura a][e06a], [Captura b][e06b], [Captura c][e06c], [Salida][e06d] | — |
| SOC-PERF-07 | `perf_est2` ve «No hay libros disponibles.», sin anuncios de PERF-A ni botones de paginación. | Pasa | [Captura][e07a], [Salida][e07b] | — |
| SOC-PERF-08 | Las 10 recargas muestran los mismos resultados y orden, entre 204 y 245 ms. El término se conserva al paginar: 20, 20 y 6 resultados. | Pasa | [Captura a][e08a], [Captura b][e08b], [Salida][e08c] | — |
| SOC-PERF-09 | La búsqueda vacía muestra «Buscar libros»; `%`, `_`, `' OR '1'='1` y `NOEXISTE-999` muestran «No hay libros disponibles.». Sin errores SQL y entre 210 y 255 ms. | Pasa | [Captura a][e09a], [Captura b][e09b], [Captura c][e09c], [Captura d][e09d], [Captura e][e09e], [Salida][e09f] | — |
| SOC-PERF-10 | `page=-1` y `page=abc` muestran la primera página en el muro y en el marketplace, sin errores. | Pasa | [Captura a][e10a], [Captura b][e10b], [Captura c][e10c], [Captura d][e10d], [Salida][e10e] | — |
| SOC-PERF-11 | Ver la tabla de tiempos. El documento más lento tardó 502 ms y el `Load` más lento 906 ms. | Pasa | [Salida][e11a] | — |
| SOC-PERF-12 | Las 4 imágenes se ven dentro de la tarjeta (1167 px de 1209), tienen `loading="lazy"` y responden HTTP 200. El texto ya se podía leer a los 503 ms, antes de descargar ninguna imagen. | Pasa | [Captura a][e12a], [Captura b][e12b], [Captura c][e12c], [Salida][e12d] | — |
| SOC-PERF-13 | El detalle muestra las 3 fotos con HTTP 200. La rejilla no descarga ninguna foto y su documento tarda 250 ms (mediana). | Pasa | [Captura a][e13a], [Captura b][e13b], [Captura c][e13c], [Salida][e13d] | — |
| SOC-PERF-14 | El invitado ve el error de permisos (Ver ChuspaSocial) en el muro y (Ver el marketplace) en el marketplace, sin datos. | Pasa | [Captura a][e14a], [Captura b][e14b], [Salida][e14c] | — |

## Observaciones y limitaciones

- No se encontraron fallos en este plan.
- Los tiempos son de un equipo local con un solo usuario; no representan un servidor con carga.
- Antes de SOC-PERF-12 se restauraron los datos iniciales, porque un primer intento se había cortado al adjuntar las imágenes.
- Las imágenes de SOC-PERF-12 se adjuntaron editando la publicación, como pide el plan. Al crear una publicación no se guardan; ese fallo está en #1660.

## Resumen

| Estado | Cantidad |
| --- | --- |
| Pasa | 14 |
| Falla | 0 |
| Bloqueado | 0 |
| Total | 14 |

## Evidencias generales

- [Datos del entorno](../manuales/evidencias/paginacion-feed-y-marketplace/00-entorno.txt)
- [Carpeta de evidencias](../manuales/evidencias/paginacion-feed-y-marketplace/)

[e01a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-01-a.png
[e01b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-01-b.png
[e01c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-01.txt
[e02a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-02-a.png
[e02b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-02-b.png
[e02c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-02-c.png
[e02d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-02.txt
[e03a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-03.txt
[e04a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-04.png
[e04b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-04.txt
[e05a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-05.txt
[e06a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-06-a.png
[e06b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-06-b.png
[e06c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-06-c.png
[e06d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-06.txt
[e07a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-07.png
[e07b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-07.txt
[e08a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-08-a.png
[e08b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-08-b.png
[e08c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-08.txt
[e09a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09-a.png
[e09b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09-b.png
[e09c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09-c.png
[e09d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09-d.png
[e09e]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09-e.png
[e09f]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-09.txt
[e10a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-10-a.png
[e10b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-10-b.png
[e10c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-10-c.png
[e10d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-10-d.png
[e10e]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-10.txt
[e11a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-11.txt
[e12a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-12-a.png
[e12b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-12-b.png
[e12c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-12-c.png
[e12d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-12.txt
[e13a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-13-a.png
[e13b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-13-b.png
[e13c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-13-c.png
[e13d]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-13.txt
[e14a]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-14-a.png
[e14b]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-14-b.png
[e14c]: ../manuales/evidencias/paginacion-feed-y-marketplace/SOC-PERF-14.txt
