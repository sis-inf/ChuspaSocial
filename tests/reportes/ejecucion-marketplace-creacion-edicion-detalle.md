# Creación, edición y detalle de anuncios

[Plan de pruebas](../casos/funcionales/marketplace-creacion-edicion-detalle.md) · 31 de diciembre de 2026

## Entorno

- Rama dev de sis-inf/ChuspaSocial, commit `826daf8db65ecae4a4ac308483d4aed8d18f81f4` (826daf8).
- Linux Mint 22.3, Moodle 4.5.15 (20261005), PHP 8.2.34 y PostgreSQL 17.11 en Docker.
- ChuspaSocial 2026111200, Chromium 161.0.8219.4 con JavaScript. Interfaz en inglés.
- Ejecución del plan mediante Playwright en la interfaz de Moodle local, con sesiones separadas y capturas del contenido de cada página.

Eva Vendedora (estudiante_soc1, ID 6) y Pedro Docente (docente_soc) estaban matriculados en Cálculo I (CURSO_SOC_A, ID 4). Luis Comprador (estudiante_soc2) solo estaba matriculado en CURSO_SOC_B (ID 5). Se usaron también el administrador y el invitado de Moodle. El anuncio 1 incluía portada.jpg y el contacto vacío.

En SOC-MKT-07, la mensajería estaba activa pero Moodle restringía el contacto y la visibilidad de perfiles entre cursos. En la instancia local se repitió con messagingallusers activado y forceloginforprofiles desactivado. Se verificaron envío y recepción, y se restauraron ambos valores originales. La primera captura documenta la restricción inicial.

## Resultados

15 casos ejecutados y aprobados. No se confirmaron defectos del plugin.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-MKT-01 | Se guardó el anuncio 1. El detalle mostró «Changes saved», Cálculo de una variable, James Stewart, 45.50 y Cálculo I. | Pasa | [M01a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M01a.png) · [M01b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M01b.png) | — |
| SOC-MKT-02 | Luis vio título, autor, precio, Eva Vendedora, foto, descripción y materia. Solo se ofreció Contact seller. | Pasa | [M02](../manuales/evidencias/marketplace-creacion-edicion-detalle/M02.png) | — |
| SOC-MKT-03 | En My courses, Pedro vio el libro disponible y Luis obtuvo «No books available». | Pasa | [M03a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M03a.png) · [M03b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M03b.png) | — |
| SOC-MKT-04 | El editor precargó la materia y la foto. Eva guardó «Cálculo de una variable (7.ª ed.)» por 40.00 y se conservaron los demás datos. | Pasa | [M04a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M04a.png) · [M04b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M04b.png) | — |
| SOC-MKT-05 | Luis no vio Edit. La URL de edición devolvió nopermissions sin formulario. | Pasa | [M05a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M05a.png) · [M05b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M05b.png) | — |
| SOC-MKT-06 | El administrador agregó «Revisado por moderación.» a la descripción. Se mantuvo Eva como vendedora. | Pasa | [M06a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M06a.png) · [M06b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M06b.png) | — |
| SOC-MKT-07 | Contact seller abrió /message/index.php?id=6. Con la configuración inicial Moodle bloqueó el contacto. Al permitir la comunicación entre cursos, Eva recibió «Hola, ¿el libro sigue disponible?» de Luis. | Pasa | [M07a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M07a.png) · [M07b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M07b.png) · [M07c](../manuales/evidencias/marketplace-creacion-edicion-detalle/M07c.png) | — |
| SOC-MKT-08 | Eva vio Edit y Mark as sold, sin botón de contacto. | Pasa | [M08](../manuales/evidencias/marketplace-creacion-edicion-detalle/M08.png) | — |
| SOC-MKT-09 | Al marcar vendido apareció «Changes saved». Tras recargar no se ofreció cambiar el estado y el libro desapareció de My courses para Pedro. | Pasa | [M09a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M09a.png) · [M09b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M09b.png) · [M09c](../manuales/evidencias/marketplace-creacion-edicion-detalle/M09c.png) | — |
| SOC-MKT-10 | El formulario rechazó 0 con «Please enter a valid price.» y siguió abierto. | Pasa | [M10](../manuales/evidencias/marketplace-creacion-edicion-detalle/M10.png) | — |
| SOC-MKT-11 | El formulario rechazó −10 con el aviso de precio inválido. | Pasa | [M11](../manuales/evidencias/marketplace-creacion-edicion-detalle/M11.png) | — |
| SOC-MKT-12 | El campo rechazó tanto abc como 10,50 y mantuvo el formulario abierto. | Pasa | [M12a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M12a.png) · [M12b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M12b.png) | — |
| SOC-MKT-13 | 10.999 produjo el aviso de precio inválido. Con 0.01 se guardó Álgebra lineal como anuncio 2 y el detalle mostró 0.01. | Pasa | [M13a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M13a.png) · [M13b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M13b.png) | — |
| SOC-MKT-14 | Al dejar el título vacío, el formulario señaló «You must supply a value here.» y no se guardó. | Pasa | [M14](../manuales/evidencias/marketplace-creacion-edicion-detalle/M14.png) | — |
| SOC-MKT-15 | El invitado recibió nopermissions en el detalle y en el alta. No se mostró el libro ni el formulario. | Pasa | [M15a](../manuales/evidencias/marketplace-creacion-edicion-detalle/M15a.png) · [M15b](../manuales/evidencias/marketplace-creacion-edicion-detalle/M15b.png) | — |
