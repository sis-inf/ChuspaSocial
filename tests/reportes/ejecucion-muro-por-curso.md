# Ejecución de pruebas manuales: muro por curso y aislamiento de matrícula

## Datos generales

- **Issue ejecutado:** #1461
- **Repositorio:** ChuspaSocial
- **Rama de trabajo:** `test/ejecucion-muro-por-curso`
- **Commit probado:** `4ccd2d8258e2a13d3731bde0bda933066fd301b4`
- **Fecha de ejecución:** 2026-12-11 / 2026-12-12
- **Entorno:**
  - Linux Mint 22.3
  - PHP 8.3.6
  - MariaDB 10.11.14
  - Firefox 159.0
  - Moodle 4.5.14+ (Build: 20260928)
  - Plugin `local_chuspasocial`: 2026111200

## Preparación del entorno

Se verificó la sincronización entre la versión instalada del plugin y la versión del código.
Se crearon cursos y usuarios de prueba para validar el aislamiento entre muros por curso.

### Cursos de prueba

- `SOC-CRS-A` — ID 3
- `SOC-CRS-B` — ID 4

### Usuarios de prueba

- `estudiante_a` — ID 3
- `estudiante_b` — ID 4
- `docente_muro` — ID 5
- Invitado de Moodle

### Matrículas configuradas

- `estudiante_a` matriculado solo en `SOC-CRS-A`
- `estudiante_b` matriculado solo en `SOC-CRS-B`
- `docente_muro` matriculado como docente en ambos cursos

### Evidencia de preparación

- `tests/manuales/evidencias/muro-por-curso/00-precondiciones.txt`

## Incidencia de entorno detectada y resuelta

Durante la primera ejecución del muro social se presentó un error HTTP 500 al acceder a `course.php` debido al uso de un enlace simbólico local del plugin, que provocaba una resolución incorrecta de `config.php`.

La incidencia correspondía al entorno local de pruebas y no al comportamiento funcional del caso manual, por lo que se corrigió la instalación local del plugin para continuar la ejecución de los casos.

## Resultados de ejecución

| ID | Resultado real | Estado | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-CRS-01 | El estudiante accede al muro del Curso A y visualiza el formulario. | Pasa | SOC-CRS-01.png, SOC-CRS-06.png | — |
| SOC-CRS-02 | Moodle rechaza el acceso al Curso B por falta de matrícula. | Pasa | SOC-CRS-02.png | — |
| SOC-CRS-03 | Moodle impide el acceso del invitado al curso. | Pasa | SOC-CRS-03.png | — |
| SOC-CRS-04 | El mensaje se publica correctamente en el Curso A. | Pasa | SOC-CRS-04.png | — |
| SOC-CRS-05 | La publicación del Curso A no aparece en el Curso B. | Pasa | SOC-CRS-05.png | — |
| SOC-CRS-06 | El formulario del estudiante no muestra la casilla de anuncio oficial. | Pasa | SOC-CRS-06.png | — |
| SOC-CRS-07 | El docente dispone de la casilla para marcar anuncios oficiales. | Pasa | SOC-CRS-07.png | — |
| SOC-CRS-08 | Se verificó la ausencia de la casilla de anuncio oficial, la capacidad postannouncement denegada y cero anuncios del estudiante. La variante de solicitud manipulada no fue ejecutada. | Bloqueado (ejecución parcial) | SOC-CRS-06.png, SOC-CRS-08-permisos.txt | — |
| SOC-CRS-09 | El anuncio se almacena como type=post en lugar de type=announcement. | Falla | SOC-CRS-09.png, SOC-CRS-09-registros.txt | #1604 |
| SOC-CRS-10 | La publicación B aparece antes que la publicación A. | Pasa | SOC-CRS-10.png | — |
| SOC-CRS-11 | Ambos envíos inválidos son rechazados y existen cero publicaciones vacías. | Pasa | SOC-CRS-11-vacio.png, SOC-CRS-11-espacios.png, SOC-CRS-11-registros.txt | — |
| SOC-CRS-12 | Se comprueba la navegación entre las dos páginas del muro. | Pasa | SOC-CRS-12-pagina-1.png, SOC-CRS-12-pagina-2.png, SOC-CRS-12-preparacion.txt | — |

## Detalle del caso fallido

### SOC-CRS-09 — Anuncio oficial publicado como publicación normal

**Resultado esperado:**
- La publicación debía guardarse con `type = announcement`.
- Debía mostrarse visualmente como anuncio oficial.
- Debía mostrarse el icono o distintivo correspondiente.

**Resultado obtenido:**
- La publicación se almacenó con `type = post`.
- La publicación se mostró como una publicación normal.
- No apareció distintivo de anuncio oficial.

**Evidencia en base de datos:**
- `SOC-CRS-09-registros.txt`

**Bug reportado:**
- Issue **#1604**: los anuncios oficiales del docente se guardan como publicaciones normales.

## Ejecución parcial de SOC-CRS-08

### Comprobaciones ejecutadas

- El estudiante no visualiza la casilla de anuncio oficial.
- La capacidad `local/chuspasocial:postannouncement` está denegada.
- No existen publicaciones de tipo `announcement` asociadas al estudiante.

### Comprobación pendiente

- Verificar el comportamiento ante una solicitud manipulada.

Esta variante no fue ejecutada, por lo que no se dispone de evidencia suficiente para confirmar su resultado.

**Estado final:** Bloqueado (ejecución parcial).

## Resumen final

- **Total de casos registrados:** 12
- **Casos aprobados:** 10
- **Casos fallidos:** 1
- **Casos bloqueados:** 1

El caso SOC-CRS-08 fue ejecutado parcialmente y
mantiene una variante pendiente de verificación.

## Archivos modificados en esta ejecución

- `tests/reportes/ejecucion-muro-por-curso.md`
- `tests/manuales/evidencias/muro-por-curso/`

## Evidencias generadas

### Archivos de texto
- `00-precondiciones.txt`
- `SOC-CRS-08-permisos.txt`
- `SOC-CRS-09-registros.txt`
- `SOC-CRS-11-registros.txt`
- `SOC-CRS-12-preparacion.txt`

### Capturas
- `SOC-CRS-01.png`
- `SOC-CRS-02.png`
- `SOC-CRS-03.png`
- `SOC-CRS-04.png`
- `SOC-CRS-05.png`
- `SOC-CRS-06.png`
- `SOC-CRS-07.png`
- `SOC-CRS-09.png`
- `SOC-CRS-10.png`
- `SOC-CRS-11-vacio.png`
- `SOC-CRS-11-espacios.png`
- `SOC-CRS-12-pagina-1.png`
- `SOC-CRS-12-pagina-2.png`
