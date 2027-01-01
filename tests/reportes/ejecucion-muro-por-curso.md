# Muro por curso y aislamiento de matrícula

[Plan de pruebas](../casos/funcionales/muro-por-curso.md) · 31 de diciembre de 2026

## Entorno

- Rama dev de sis-inf/ChuspaSocial, commit `826daf8db65ecae4a4ac308483d4aed8d18f81f4` (826daf8).
- Linux Mint 22.3, Moodle 4.5.15 (20261005), PHP 8.2.34 y PostgreSQL 17.11 en Docker.
- ChuspaSocial 2026111200, Chromium 161.0.8219.4 con JavaScript. Interfaz en inglés.
- Ejecución del plan mediante Playwright en la interfaz de Moodle local, con sesiones separadas y capturas del contenido de cada página.

Curso A (SOC-CRS-A, ID 2) tenía a Ana CursoA (estudiante_a) y Curso B (SOC-CRS-B, ID 3) a Bruno CursoB (estudiante_b). Diana Muro (docente_muro) tenía edición en ambos. Se usó la sesión de invitado de Moodle.

Los permisos y el tipo de publicación se comprobaron desde el navegador. No se consultó directamente la base ni se alteraron solicitudes. Para paginar se agregaron 16 entradas numeradas a las cinco existentes.

## Resultados

12 casos ejecutados y aprobados. No se confirmaron defectos del plugin.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-CRS-01 | Ana accedió a Curso A. Vio el editor y el muro sin publicaciones. | Pasa | [C01](../manuales/evidencias/muro-por-curso/C01.png) | — |
| SOC-CRS-02 | Al abrir directamente el muro B, Moodle redirigió a matriculación. No mostró publicaciones ni formulario. | Pasa | [C02](../manuales/evidencias/muro-por-curso/C02.png) | — |
| SOC-CRS-03 | El invitado recibió «Guests cannot access this course» y la opción de iniciar sesión. No vio el muro. | Pasa | [C03](../manuales/evidencias/muro-por-curso/C03.png) | — |
| SOC-CRS-04 | El muro A mostró «Prueba SOC-CRS-04: material de estudio de la materia.» con Ana como autora. | Pasa | [C04](../manuales/evidencias/muro-por-curso/C04.png) | — |
| SOC-CRS-05 | Bruno abrió Curso B y vio el muro vacío. El mensaje de Ana seguía en A. | Pasa | [C05](../manuales/evidencias/muro-por-curso/C05.png) | — |
| SOC-CRS-06 | Ana pudo escribir, adjuntar imágenes y elegir etiquetas. El formulario no ofreció marcar un anuncio. | Pasa | [C06](../manuales/evidencias/muro-por-curso/C06.png) | — |
| SOC-CRS-07 | Diana pudo seleccionar «Mark as announcement» en el formulario de Curso A. | Pasa | [C07](../manuales/evidencias/muro-por-curso/C07.png) | — |
| SOC-CRS-08 | Sin casilla de anuncio, Ana envió «Prueba SOC-CRS-08: intento de anuncio oficial.» y apareció como publicación normal. Comprobación limitada a la interfaz. | Pasa | [C08](../manuales/evidencias/muro-por-curso/C08.png) | — |
| SOC-CRS-09 | Diana publicó el texto de prueba con la casilla marcada. La tarjeta mostró el megáfono y «Anuncio oficial». | Pasa | [C09](../manuales/evidencias/muro-por-curso/C09.png) | — |
| SOC-CRS-10 | Tras recargar, el mensaje posterior 10-B apareció encima de 10-A. | Pasa | [C10](../manuales/evidencias/muro-por-curso/C10.png) | — |
| SOC-CRS-11 | El editor vacío y el texto de tres espacios devolvieron «The post cannot be empty.». El muro conservó las cinco entradas. | Pasa | [C11a](../manuales/evidencias/muro-por-curso/C11a.png) · [C11b](../manuales/evidencias/muro-por-curso/C11b.png) | — |
| SOC-CRS-12 | Con 21 publicaciones, la página 0 mostró 20 en orden descendente. Next llevó a la más antigua y Previous recuperó las 20 iniciales. | Pasa | [C12a](../manuales/evidencias/muro-por-curso/C12a.png) · [C12b](../manuales/evidencias/muro-por-curso/C12b.png) · [C12c](../manuales/evidencias/muro-por-curso/C12c.png) | — |
