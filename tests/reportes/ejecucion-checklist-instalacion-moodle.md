# Ejecución del checklist de instalación, actualización y tablas XMLDB

## Datos generales

- Issue de ejecución: #1466.
- Issue de planificación: #1366.
- Plan: [`tests/manuales/checklists/checklist-instalacion-moodle.md`](../../tests/manuales/checklists/checklist-instalacion-moodle.md).
- Rama: `test/ejecucion-checklist-instalacion-moodle`.
- Fecha de ejecución: 2026-12-25.
- Commit probado: `e555b43245f97364ed932dea7bdca06c8cabaec7`.

## Entorno de pruebas

- Sistema operativo: Windows 11 Pro 10.0.26300.
- Moodle: 4.5.17+ (Build: 20261215).
- PHP: 8.3.33.
- Bases de datos: MariaDB 10.11.10 y PostgreSQL 16.6.
- Git: 2.55.0.
- Navegador: Chrome 159.0.8154.113.
- Servidor web: Apache 2.4.68.
- URL local: `http://localhost:8091` a `8094` (MariaDB) y `8095` a `8098` (PostgreSQL).
- Idioma: español.
- Plugin: `local_chuspasocial` 0.1.0 (2026111200).

## Preparación

El checklist se ejecutó completo con los dos motores. En cada uno se usaron cuatro
instalaciones aisladas: web (casos 1, 5, 11 a 13 y 18), CLI (casos 6, 10, 19 y 20), origen
A `921bdf7` (casos 14, 16 y 17) y origen B `3bc76d0` (casos 15 y 16). Las comprobaciones de
tablas se hicieron en la instalación web y en la de CLI.

Se crearon los cursos INS-A e INS-B y las cuentas `docente_ins`, `estudiante_a` y
`estudiante_b`. Los pasos de navegador se hicieron en Chrome con un script que sigue el
orden del checklist y guarda la captura y el texto de cada página. La depuración estaba en
nivel DESARROLLADOR.

## Resultados de ejecución

### MariaDB 10.11.10

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-CHK-INS-01 | Moodle 4.5.17+, PHP 8.3.33 y MariaDB 10.11.10. La página Entorno marca los requisitos en OK y el SHA queda registrado. | Pasa | [Captura a][m01a], [Captura b][m01b], [Salida web][m01c], [Salida][m01d] | — |
| SOC-CHK-INS-02 | No se ejecutó: el caso pide un sistema Linux y el equipo tiene Windows, sin WSL. | Bloqueado | [Salida][m02a] | — |
| SOC-CHK-INS-03 | La junction apunta a `ChuspaSocial\src`, `version.php` es accesible y los hashes coinciden. Ver observaciones. | Pasa | [Salida][m03a] | — |
| SOC-CHK-INS-04 | La copia tiene 134 archivos, igual que el origen, sin diferencias y sin una carpeta `src` anidada. | Pasa | [Salida][m04a] | — |
| SOC-CHK-INS-05 | La instalación web termina con «Éxito» y el plugin queda registrado con 0.1.0 (2026111200) y siete tablas. | Pasa | [Captura a][m05a], [Captura b][m05b], [Captura c][m05c], [Captura d][m05d], [Salida ajustes][m05e], [Salida web][m05f] | — |
| SOC-CHK-INS-06 | `upgrade.php --non-interactive` termina con código 0, versión 2026111200 y siete tablas, sin errores. | Pasa | [Salida][m06a] | — |
| SOC-CHK-INS-07 | Existen exactamente las siete tablas declaradas, todas con 0 filas. | Pasa | [Salida][m07a] | — |
| SOC-CHK-INS-08 | Todos los campos coinciden con `install.xml`: `category` admite NULL, `hidden` tiene 0 por defecto y `price` es (10,2). | Pasa | [Salida][m08a] | — |
| SOC-CHK-INS-09 | Las claves primarias y los índices de las siete tablas coinciden con `install.xml`. El editor XMLDB abre el archivo y lista las siete tablas. | Pasa | [Captura][m09a], [Salida web][m09b], [Salida][m09c] | — |
| SOC-CHK-INS-10 | Los tres segundos INSERT (reacción, curso de anuncio y seguimiento) se rechazan con `ERROR 1062 (23000): Duplicate entry` y queda una sola fila por combinación. | Pasa | [Salida][m10a] | — |
| SOC-CHK-INS-11 | Hay diez capacidades: nueve de sistema y `postannouncement` de curso. Los roles estándar tienen los permisos de `access.php`. | Pasa | [Captura a][m11a], [Captura b][m11b], [Salida web][m11c], [Salida][m11d] | — |
| SOC-CHK-INS-12 | Docente y estudiantes tienen `view` y `post`. El docente puede anunciar en INS-A y no en INS-B; los estudiantes no pueden en ninguno. Nadie tiene `moderate`. | Pasa | [Captura][m12a], [Salida][m12b] | — |
| SOC-CHK-INS-13 | El invitado no tiene `view`, `post`, `createlisting` ni `moderate`, y `index.php` muestra el error de permisos (Ver ChuspaSocial). | Pasa | [Captura a][m13a], [Captura b][m13b], [Salida][m13c] | — |
| SOC-CHK-INS-14 | Desde `921bdf7` (2026101800) la actualización termina con código 0 en 2026111200. `category` existe una vez y admite NULL; el anuncio previo la tiene en NULL. También se agregan los dos `hidden`. | Pasa | [Salida][m14a] | — |
| SOC-CHK-INS-15 | Desde `3bc76d0` (2026111100) la actualización termina con código 0 en 2026111200. Los dos `hidden` existen una vez, NOT NULL con 0 por defecto, y `category` se conserva. | Pasa | [Salida][m15a] | — |
| SOC-CHK-INS-16 | La publicación, el comentario y el anuncio conservan sus IDs, textos, precio y relaciones. `category` queda en NULL en el origen A y en `QA` en el B; `hidden` vale 0 en ambos. | Pasa | [Salida origen A][m16a], [Salida origen B][m16b] | — |
| SOC-CHK-INS-17 | Las dos ejecuciones responden «No se necesita actualizar la versión instalada» con código 0, y no hay diferencias en metadatos ni conteos. | Pasa | [Salida][m17a] | — |
| SOC-CHK-INS-18 | Moodle avisa que no puede abrir `local/chuspasocial/version.php` y que el plugin no declara `$plugin->component`. No queda versión registrada ni se crea ninguna tabla. | Pasa | [Captura][m18a], [Salida web][m18b], [Salida][m18c] | — |
| SOC-CHK-INS-19 | La desinstalación web termina con «Éxito». No quedan tablas, capacidades ni configuración del plugin; los usuarios y los cursos INS-A e INS-B siguen. Tras retirar la carpeta no hay reinstalación pendiente. | Pasa | [Captura a][m19a], [Captura b][m19b], [Captura c][m19c], [Captura d][m19d], [Salida web final][m19e], [Salida web][m19f], [Salida][m19g] | — |
| SOC-CHK-INS-20 | La reinstalación termina con código 0, versión 2026111200, siete tablas y diez capacidades. Los datos de prueba anteriores no reaparecen. | Pasa | [Salida][m20a] | — |

### PostgreSQL 16.6

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-CHK-INS-01 | Moodle 4.5.17+, PHP 8.3.33 y PostgreSQL 16.6. La página Entorno marca los requisitos en OK y el SHA queda registrado. | Pasa | [Captura a][p01a], [Captura b][p01b], [Salida web][p01c], [Salida][p01d] | — |
| SOC-CHK-INS-02 | No se ejecutó: el caso pide un sistema Linux y el equipo tiene Windows, sin WSL. | Bloqueado | [Salida][p02a] | — |
| SOC-CHK-INS-03 | La junction apunta a `ChuspaSocial\src`, `version.php` es accesible y los hashes coinciden. Ver observaciones. | Pasa | [Salida][p03a] | — |
| SOC-CHK-INS-04 | La copia tiene 134 archivos, igual que el origen, sin diferencias y sin una carpeta `src` anidada. | Pasa | [Salida][p04a] | — |
| SOC-CHK-INS-05 | La instalación web termina con «Éxito» y el plugin queda registrado con 0.1.0 (2026111200) y siete tablas. | Pasa | [Captura a][p05a], [Captura b][p05b], [Captura c][p05c], [Captura d][p05d], [Salida ajustes][p05e], [Salida web][p05f] | — |
| SOC-CHK-INS-06 | `upgrade.php --non-interactive` termina con código 0, versión 2026111200 y siete tablas, sin errores. | Pasa | [Salida][p06a] | — |
| SOC-CHK-INS-07 | Existen exactamente las siete tablas declaradas, todas con 0 filas. | Pasa | [Salida][p07a] | — |
| SOC-CHK-INS-08 | Todos los campos coinciden con `install.xml`: `category` admite NULL, `hidden` tiene 0 por defecto y `price` es (10,2). | Pasa | [Salida][p08a] | — |
| SOC-CHK-INS-09 | Las claves primarias y los índices de las siete tablas coinciden con `install.xml`. El editor XMLDB abre el archivo y lista las siete tablas. | Pasa | [Captura][p09a], [Salida web][p09b], [Salida][p09c] | — |
| SOC-CHK-INS-10 | Los tres segundos INSERT (reacción, curso de anuncio y seguimiento) se rechazan con `duplicate key value violates unique constraint` y queda una sola fila por combinación. | Pasa | [Salida][p10a] | — |
| SOC-CHK-INS-11 | Hay diez capacidades: nueve de sistema y `postannouncement` de curso. Los roles estándar tienen los permisos de `access.php`. | Pasa | [Captura a][p11a], [Captura b][p11b], [Salida web][p11c], [Salida][p11d] | — |
| SOC-CHK-INS-12 | Docente y estudiantes tienen `view` y `post`. El docente puede anunciar en INS-A y no en INS-B; los estudiantes no pueden en ninguno. Nadie tiene `moderate`. | Pasa | [Captura][p12a], [Salida][p12b] | — |
| SOC-CHK-INS-13 | El invitado no tiene `view`, `post`, `createlisting` ni `moderate`, y `index.php` muestra el error de permisos (Ver ChuspaSocial). | Pasa | [Captura a][p13a], [Captura b][p13b], [Salida][p13c] | — |
| SOC-CHK-INS-14 | Desde `921bdf7` (2026101800) la actualización termina con código 0 en 2026111200. `category` existe una vez y admite NULL; el anuncio previo la tiene en NULL. También se agregan los dos `hidden`. | Pasa | [Salida][p14a] | — |
| SOC-CHK-INS-15 | Desde `3bc76d0` (2026111100) la actualización termina con código 0 en 2026111200. Los dos `hidden` existen una vez, NOT NULL con 0 por defecto, y `category` se conserva. | Pasa | [Salida][p15a] | — |
| SOC-CHK-INS-16 | La publicación, el comentario y el anuncio conservan sus IDs, textos, precio y relaciones. `category` queda en NULL en el origen A y en `QA` en el B; `hidden` vale 0 en ambos. | Pasa | [Salida origen A][p16a], [Salida origen B][p16b] | — |
| SOC-CHK-INS-17 | Las dos ejecuciones responden «No se necesita actualizar la versión instalada» con código 0, y no hay diferencias en metadatos ni conteos. | Pasa | [Salida][p17a] | — |
| SOC-CHK-INS-18 | Moodle avisa que no puede abrir `local/chuspasocial/version.php` y que el plugin no declara `$plugin->component`. No queda versión registrada ni se crea ninguna tabla. | Pasa | [Captura][p18a], [Salida web][p18b], [Salida][p18c] | — |
| SOC-CHK-INS-19 | La desinstalación web termina con «Éxito». No quedan tablas, capacidades ni configuración del plugin; los usuarios y los cursos INS-A e INS-B siguen. Tras retirar la carpeta no hay reinstalación pendiente. | Pasa | [Captura a][p19a], [Captura b][p19b], [Captura c][p19c], [Captura d][p19d], [Salida web final][p19e], [Salida web][p19f], [Salida][p19g] | — |
| SOC-CHK-INS-20 | La reinstalación termina con código 0, versión 2026111200, siete tablas y diez capacidades. Los datos de prueba anteriores no reaparecen. | Pasa | [Salida][p20a] | — |

## Observaciones y limitaciones

- No se encontraron fallos en este checklist.
- SOC-CHK-INS-02 queda bloqueado por el sistema operativo: hay que ejecutarlo en Linux.
- En SOC-CHK-INS-03 la junction cumple lo que pide el caso, pero las páginas del plugin no cargan a través de ella: PHP resuelve la ruta real y no encuentra `config.php`. Por eso las instalaciones se hicieron con la copia de SOC-CHK-INS-04.
- Las evidencias de los casos 03 y 04 son comunes a los dos motores, porque no usan la base de datos.
- En SOC-CHK-INS-18, mientras la carpeta mal ubicada existe, «Vista general de extensiones» muestra una fila de `local_chuspasocial`, pero sin versión instalada.
- La captura de la página Entorno (SOC-CHK-INS-01) se tomó al terminar la ejecución, con el plugin ya instalado.

## Resumen

### Resumen de MariaDB 10.11.10

| Estado | Cantidad |
| --- | --- |
| Pasa | 19 |
| Falla | 0 |
| Bloqueado | 1 |
| Total | 20 |

### Resumen de PostgreSQL 16.6

| Estado | Cantidad |
| --- | --- |
| Pasa | 19 |
| Falla | 0 |
| Bloqueado | 1 |
| Total | 20 |

## Evidencias generales

- [Datos del entorno](../manuales/evidencias/checklist-instalacion-moodle/00-entorno.txt)
- [Carpeta de evidencias](../manuales/evidencias/checklist-instalacion-moodle/)

[m01a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-01-a.png
[m01b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-01-b.png
[m01c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-01-web.txt
[m01d]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-01.txt
[m02a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-02.txt
[m03a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-03.txt
[m04a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-04.txt
[m05a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-a.png
[m05b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-b.png
[m05c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-c.png
[m05d]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-d.png
[m05e]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-ajustes.txt
[m05f]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-05-web.txt
[m06a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-06.txt
[m07a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-07.txt
[m08a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-08.txt
[m09a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-09.png
[m09b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-09-web.txt
[m09c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-09.txt
[m10a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-10.txt
[m11a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-11-a.png
[m11b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-11-b.png
[m11c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-11-web.txt
[m11d]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-11.txt
[m12a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-12.png
[m12b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-12.txt
[m13a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-13-a.png
[m13b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-13-b.png
[m13c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-13.txt
[m14a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-14.txt
[m15a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-15.txt
[m16a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-16-moodle_ins_old_a.txt
[m16b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-16-moodle_ins_old_b.txt
[m17a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-17.txt
[m18a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-18.png
[m18b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-18-web.txt
[m18c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-18.txt
[m19a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-a.png
[m19b]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-b.png
[m19c]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-c.png
[m19d]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-d.png
[m19e]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-web-final.txt
[m19f]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19-web.txt
[m19g]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-19.txt
[m20a]: ../manuales/evidencias/checklist-instalacion-moodle/mariadb/SOC-CHK-INS-20.txt
[p01a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-01-a.png
[p01b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-01-b.png
[p01c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-01-web.txt
[p01d]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-01.txt
[p02a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-02.txt
[p03a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-03.txt
[p04a]: ../manuales/evidencias/checklist-instalacion-moodle/SOC-CHK-INS-04.txt
[p05a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-a.png
[p05b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-b.png
[p05c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-c.png
[p05d]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-d.png
[p05e]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-ajustes.txt
[p05f]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-05-web.txt
[p06a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-06.txt
[p07a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-07.txt
[p08a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-08.txt
[p09a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-09.png
[p09b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-09-web.txt
[p09c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-09.txt
[p10a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-10.txt
[p11a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-11-a.png
[p11b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-11-b.png
[p11c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-11-web.txt
[p11d]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-11.txt
[p12a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-12.png
[p12b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-12.txt
[p13a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-13-a.png
[p13b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-13-b.png
[p13c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-13.txt
[p14a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-14.txt
[p15a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-15.txt
[p16a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-16-moodle_ins_old_a_pg.txt
[p16b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-16-moodle_ins_old_b_pg.txt
[p17a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-17.txt
[p18a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-18.png
[p18b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-18-web.txt
[p18c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-18.txt
[p19a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-a.png
[p19b]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-b.png
[p19c]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-c.png
[p19d]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-d.png
[p19e]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-web-final.txt
[p19f]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19-web.txt
[p19g]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-19.txt
[p20a]: ../manuales/evidencias/checklist-instalacion-moodle/pgsql/SOC-CHK-INS-20.txt
