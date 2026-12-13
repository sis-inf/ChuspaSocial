# Plan de pruebas manuales: edición y eliminación de publicaciones

## 1. Objetivo y alcance

### 1.1. Objetivo

Planificar las pruebas manuales de la edición y la eliminación de publicaciones del muro de ChuspaSocial, basadas en
el comportamiento vigente en `dev`.

### 1.2. Archivos revisados

- `src/post_edit.php`: página de edición; solo el autor puede abrirla, aunque la URL se arme a mano.
- `src/classes/form/post_form.php`: formulario y validación del contenido (vacío y longitud máxima de 2000
  caracteres).
- `src/classes/local/post_service.php`: `update_post()`, `delete_post()` (autor o moderador) y `can_view()`.

### 1.3. Funcionalidades incluidas

- Edición de una publicación propia desde el botón **Editar publicación** del muro (`post.mustache`), que solo ve el
  autor, o desde la ruta `/local/chuspasocial/post_edit.php?id=ID_POST`.
- Cambio de texto y de etiquetas, marca **Editado** en el muro y regreso al muro de la publicación.
- Intento de editar una publicación ajena por URL directa (otro usuario del curso, usuario de otro curso e invitado).
- Validación de contenido vacío, solo espacios y contenido de más de 2000 caracteres.
- Eliminación por el autor y por un moderador, y verificación de que la publicación desaparece del muro.
- Intento de eliminar una publicación ajena por URL directa.
- Ocultación por un moderador de una publicación reportada desde **Moderación** (`/local/chuspasocial/moderation.php`).

### 1.4. Fuera del alcance

- Creación de publicaciones y anuncios (solo se usan como preparación).
- Imágenes de la publicación, comentarios, reacciones y notificaciones.
- Pruebas automatizadas (PHPUnit y Behat).

### 1.5. Limitación conocida en `dev`

`post_service::delete_post()` existe, pero en `dev` ninguna pantalla, servicio web ni módulo JavaScript lo invoca: no
hay botón ni acción de **Eliminar publicación** en la interfaz, ni una ruta para eliminar por URL. Los casos
SOC-EDIT-13, SOC-EDIT-14 y SOC-EDIT-16 describen el resultado esperado por el issue y, mientras esa acción no exista,
se espera registrarlos como **Bloqueado** y abrir el bug correspondiente. La moderación sí permite **ocultar**
contenido reportado (SOC-EDIT-15).

## 2. Entorno y precondiciones

### 2.1. Entorno requerido

- Plataforma: Moodle 4.5 LTS.
- PHP: versión 8.1, 8.2 u 8.3.
- Base de datos: MariaDB o PostgreSQL.
- Ubicación del plugin: `moodle/local/chuspasocial`.
- JavaScript: modo desarrollador habilitado o archivos AMD compilados (el botón **Reportar contenido** abre un modal
  AMD).
- Plugin `local_chuspasocial` instalado y habilitado.
- Navegador: versión actualizada de Chrome, Firefox o equivalente.

### 2.2. Cuentas de prueba

| Usuario | Nombre de usuario propuesto | Función |
| --- | --- | --- |
| Administrador | `admin_soc` | Moderador: tiene `local/chuspasocial:moderate` como administrador del sitio. |
| Docente | `docente_soc` | Docente inscrito en `CURSO_SOC_A`; ve las publicaciones del curso, pero no es autor. |
| Estudiante 1 | `estudiante_soc1` | Autor de las publicaciones de prueba, inscrito en `CURSO_SOC_A`. |
| Estudiante 2 | `estudiante_soc2` | Inscrito solo en `CURSO_SOC_B`; no puede ver las publicaciones de `CURSO_SOC_A`. |
| Invitado | Acceso de invitado | Comprobar que no puede editar. |

### 2.3. Datos de prueba

- Crear los cursos `CURSO_SOC_A` y `CURSO_SOC_B` e inscribir las cuentas como indica la tabla anterior.
- Con `estudiante_soc1`, abrir `/local/chuspasocial/course.php?id=ID_CURSO_A` y publicar tres publicaciones:
  `Publicación original para editar`, `Publicación para eliminar por el autor` y
  `Publicación para eliminar por el moderador`.
- Anotar el ID real de cada publicación (`ID_POST_EDITAR`, `ID_POST_BORRAR_AUTOR`, `ID_POST_BORRAR_MOD`): se ve en el
  enlace del botón **Editar publicación** (`post_edit.php?id=...`) que solo muestra el autor.
- Preparar un texto de 2000 caracteres y otro de 2001 caracteres, por ejemplo con
  `python3 -c "print('a' * 2000)"` y `python3 -c "print('a' * 2001)"`.

### 2.4. Consideraciones previas

- Las pruebas de edición usan `ID_POST_EDITAR`; si un caso lo modifica, los siguientes parten del último contenido
  guardado.
- Tras cada guardado, la página vuelve al muro del curso (`course.php?id=ID_CURSO_A`).
- La marca **· Editado** aparece cuando la fecha de modificación es posterior a la de creación: esperar al menos unos
  segundos entre publicar en 2.3 y ejecutar SOC-EDIT-01.
- Los mensajes de error de permisos son los estándar de Moodle (`nopermissions`) y mencionan la acción
  **Editar publicación**.

## 3. Casos de prueba

### SOC-EDIT-01. Editar el texto de una publicación propia

**Tipo:** Válido.

**Escenario:** el autor cambia el texto de su publicación.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Publicación: `ID_POST_EDITAR`.
- Nuevo contenido: `Publicación editada por el autor`.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_soc1` y abrir `/local/chuspasocial/course.php?id=ID_CURSO_A`.
2. En la publicación `Publicación original para editar`, pulsar **Editar publicación**.
3. Comprobar que la página muestra el encabezado **Editar publicación** y el campo **Contenido de la publicación**
   con el texto actual.
4. Reemplazar el texto por `Publicación editada por el autor` y pulsar **Publicar**.

**Resultado esperado verificable:**
La página vuelve al muro de `CURSO_SOC_A`. La publicación muestra `Publicación editada por el autor` y, junto al
autor, la marca **· Editado**. No se crea una publicación nueva.

### SOC-EDIT-02. Editar las etiquetas de una publicación propia

**Tipo:** Válido.

**Escenario:** el autor agrega etiquetas a su publicación.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Publicación: `ID_POST_EDITAR`.
- Etiquetas: `parcial`, `algebra`.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR` con `estudiante_soc1`.
2. En **Etiquetas**, escribir `parcial` y `algebra`.
3. Pulsar **Publicar**.
4. Volver a abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.

**Resultado esperado verificable:**
En el muro, la publicación muestra las etiquetas `parcial` y `algebra`. En el paso 4, el campo **Etiquetas** aparece
precargado con las dos etiquetas.

### SOC-EDIT-03. Cancelar la edición

**Tipo:** Válido.

**Escenario:** el autor abre la edición y la cancela sin guardar.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Texto escrito y no guardado: `Este texto no debe guardarse`.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.
2. Reemplazar el contenido por `Este texto no debe guardarse`.
3. Pulsar **Cancelar**.

**Resultado esperado verificable:**
La página vuelve al muro de `CURSO_SOC_A` y la publicación conserva el contenido anterior; `Este texto no debe
guardarse` no aparece en el muro.

### SOC-EDIT-04. El botón Editar publicación solo lo ve el autor

**Tipo:** Válido.

**Escenario:** otro usuario del mismo curso ve la publicación pero no la opción de editarla.

**Datos de entrada concretos:**

- Usuario: `docente_soc`.
- Ruta: `/local/chuspasocial/course.php?id=ID_CURSO_A`.

**Pasos de ejecución:**

1. Iniciar sesión con `docente_soc`.
2. Abrir el muro de `CURSO_SOC_A`.
3. Buscar la publicación de `estudiante_soc1` editada en SOC-EDIT-01.

**Resultado esperado verificable:**
La publicación es visible, pero no muestra el botón **Editar publicación**.

### SOC-EDIT-05. Editar una publicación ajena por URL directa (mismo curso)

**Tipo:** Inválido.

**Escenario:** un usuario que puede ver la publicación intenta editarla armando la URL.

**Datos de entrada concretos:**

- Usuario: `docente_soc`.
- Ruta: `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.

**Pasos de ejecución:**

1. Con la sesión de `docente_soc`, abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
Moodle muestra un error de permisos (`nopermissions`) que menciona **Editar publicación**. No se muestra el formulario
y el contenido de la publicación no cambia.

### SOC-EDIT-06. Editar una publicación de otro curso por URL directa

**Tipo:** Inválido.

**Escenario:** un usuario no inscrito en el curso de la publicación intenta editarla.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc2` (inscrito solo en `CURSO_SOC_B`).
- Ruta: `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_soc2`.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
No se muestra el formulario **Editar publicación**: Moodle impide el acceso al curso o muestra el error de permisos.
El contenido de la publicación no cambia.

### SOC-EDIT-07. Guardar con el contenido vacío

**Tipo:** Inválido.

**Escenario:** el autor borra todo el texto e intenta guardar.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Contenido: vacío.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.
2. Borrar todo el texto de **Contenido de la publicación**.
3. Pulsar **Publicar**.

**Resultado esperado verificable:**
El formulario no se guarda y muestra junto al campo el error `La publicación no puede estar vacía.`. La publicación
conserva su contenido anterior.

### SOC-EDIT-08. Guardar con solo espacios

**Tipo:** Borde.

**Escenario:** el contenido tiene solo espacios en blanco.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Contenido: cinco espacios en blanco.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.
2. Reemplazar el contenido por cinco espacios.
3. Pulsar **Publicar**.

**Resultado esperado verificable:**
Se rechaza igual que el contenido vacío, con el error `La publicación no puede estar vacía.`.

### SOC-EDIT-09. Contenido que excede el límite de 2000 caracteres

**Tipo:** Inválido.

**Escenario:** el autor guarda un texto de 2001 caracteres.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Contenido: el texto de 2001 caracteres preparado en 2.3.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.
2. Pegar el texto de 2001 caracteres en **Contenido de la publicación**.
3. Pulsar **Publicar**.

**Resultado esperado verificable:**
El formulario no se guarda y muestra junto al campo el error `Longitud máxima de las publicaciones` (texto del string
`maxpostlength` en `dev`). La publicación conserva su contenido anterior.

### SOC-EDIT-10. Contenido de exactamente 2000 caracteres

**Tipo:** Borde.

**Escenario:** el autor guarda un texto justo en el límite.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Contenido: el texto de 2000 caracteres preparado en 2.3.

**Pasos de ejecución:**

1. Abrir `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.
2. Pegar el texto de 2000 caracteres y pulsar **Publicar**.

**Resultado esperado verificable:**
La edición se guarda: la página vuelve al muro y la publicación muestra el texto de 2000 caracteres con la marca
**· Editado**.

### SOC-EDIT-11. Editar una publicación que no existe

**Tipo:** Inválido.

**Escenario:** se abre la edición con un ID inexistente.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Ruta: `/local/chuspasocial/post_edit.php?id=999999`.

**Pasos de ejecución:**

1. Con la sesión de `estudiante_soc1`, abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
Moodle muestra un error de registro inválido (`invalidrecord`) y no muestra ningún formulario.

### SOC-EDIT-12. Intento de edición como invitado

**Tipo:** Inválido.

**Escenario:** un invitado intenta abrir la edición de una publicación.

**Datos de entrada concretos:**

- Usuario: acceso de invitado.
- Ruta: `/local/chuspasocial/post_edit.php?id=ID_POST_EDITAR`.

**Pasos de ejecución:**

1. Cerrar sesión y entrar como invitado.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
No se muestra el formulario **Editar publicación**: Moodle pide iniciar sesión o muestra un error de permisos. La
publicación no cambia.

### SOC-EDIT-13. Eliminación por el autor

**Tipo:** Válido.

**Escenario:** el autor elimina su propia publicación y comprueba que desaparece del muro.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Publicación: `ID_POST_BORRAR_AUTOR` (`Publicación para eliminar por el autor`).

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_soc1` y abrir el muro de `CURSO_SOC_A`.
2. Buscar en la publicación `Publicación para eliminar por el autor` una acción **Eliminar publicación**.
3. Si existe, pulsarla y confirmar.
4. Recargar el muro de `CURSO_SOC_A` con `estudiante_soc1` y con `docente_soc`.

**Resultado esperado verificable:**
La publicación desaparece del muro para ambos usuarios, junto con sus comentarios y reacciones. En `dev` no existe la
acción **Eliminar publicación** en la interfaz (ver 1.5): registrar el caso como **Bloqueado** y abrir el bug.

### SOC-EDIT-14. Eliminación por un moderador

**Tipo:** Válido.

**Escenario:** un moderador elimina la publicación de otro usuario.

**Datos de entrada concretos:**

- Usuario: `admin_soc` (moderador).
- Publicación: `ID_POST_BORRAR_MOD` (`Publicación para eliminar por el moderador`), cuyo autor es `estudiante_soc1`.

**Pasos de ejecución:**

1. Iniciar sesión con `admin_soc` y abrir `/local/chuspasocial/course.php?id=ID_CURSO_A`.
2. Buscar en la publicación `Publicación para eliminar por el moderador` una acción **Eliminar publicación**.
3. Si existe, pulsarla y confirmar.
4. Recargar el muro de `CURSO_SOC_A` con `admin_soc` y con `estudiante_soc1`.

**Resultado esperado verificable:**
La publicación desaparece del muro para ambos usuarios, aunque el moderador no sea el autor. En `dev` no existe la
acción **Eliminar publicación** en la interfaz (ver 1.5): registrar el caso como **Bloqueado** y abrir el bug.

### SOC-EDIT-15. Un moderador oculta una publicación reportada

**Tipo:** Válido.

**Escenario:** un usuario reporta una publicación y un moderador la oculta desde **Moderación**.

**Datos de entrada concretos:**

- Usuario que reporta: `docente_soc`.
- Moderador: `admin_soc`.
- Publicación: `ID_POST_BORRAR_MOD`.
- Motivo del reporte: `Contenido de prueba para moderación`.

**Pasos de ejecución:**

1. Con `docente_soc`, abrir el muro de `CURSO_SOC_A` y pulsar **Reportar contenido** en la publicación
   `Publicación para eliminar por el moderador`.
2. En el modal **Reportar**, escribir el motivo de los datos de entrada en **Motivo del reporte**, pulsar
   **Reportar** y comprobar el aviso `Reporte enviado`.
3. Con `admin_soc`, abrir `/local/chuspasocial/moderation.php` y comprobar que el reporte aparece en
   **Reportes abiertos**.
4. Pulsar **Ocultar contenido** en ese reporte.
5. Con `docente_soc`, recargar el muro de `CURSO_SOC_A`.

**Resultado esperado verificable:**
En el paso 4, Moodle muestra la notificación `Cambios guardados` y el reporte deja de estar en **Reportes abiertos**.
En el paso 5, la publicación ya no aparece en el muro de `CURSO_SOC_A`.

### SOC-EDIT-16. Eliminar una publicación ajena por URL directa

**Tipo:** Inválido.

**Escenario:** un usuario que ve la publicación, pero no es su autor ni moderador, intenta eliminarla armando la URL.

**Datos de entrada concretos:**

- Usuario: `docente_soc` (inscrito en `CURSO_SOC_A`, sin `local/chuspasocial:moderate`).
- Publicación: `ID_POST_BORRAR_AUTOR` (`Publicación para eliminar por el autor`), cuyo autor es `estudiante_soc1`.
- Ruta: `/local/chuspasocial/post_delete.php?id=ID_POST_BORRAR_AUTOR` (sigue el formato de `post_edit.php`; si al
  ejecutar el caso la eliminación usa otra ruta, usar esa).

**Pasos de ejecución:**

1. Iniciar sesión con `docente_soc`.
2. Abrir la ruta de los datos de entrada.
3. Abrir el muro de `CURSO_SOC_A` con `docente_soc` y con `estudiante_soc1`.

**Resultado esperado verificable:**
En el paso 2, Moodle muestra un error de permisos (`nopermissions`) que menciona `delete this post`, el mismo que
lanza `post_service::delete_post()` cuando quien elimina no es el autor ni moderador. En el paso 3, la publicación
`Publicación para eliminar por el autor` sigue visible para ambos usuarios, con sus comentarios y reacciones. En `dev`
no existe ninguna ruta de eliminación (ver 1.5): si el paso 2 devuelve una página de archivo no encontrado, comprobar
igualmente el paso 3, registrar el caso como **Bloqueado** y abrir el bug.

## 4. Plantilla de registro de resultados

Completar esta tabla durante la ejecución de las pruebas manuales. No registrar resultados como aprobados sin haber
ejecutado el caso y obtenido evidencia.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-EDIT-01 | | | | |
| SOC-EDIT-02 | | | | |
| SOC-EDIT-03 | | | | |
| SOC-EDIT-04 | | | | |
| SOC-EDIT-05 | | | | |
| SOC-EDIT-06 | | | | |
| SOC-EDIT-07 | | | | |
| SOC-EDIT-08 | | | | |
| SOC-EDIT-09 | | | | |
| SOC-EDIT-10 | | | | |
| SOC-EDIT-11 | | | | |
| SOC-EDIT-12 | | | | |
| SOC-EDIT-13 | | | | |
| SOC-EDIT-14 | | | | |
| SOC-EDIT-15 | | | | |
| SOC-EDIT-16 | | | | |

**Nota:** la ejecución de estos casos debe realizarse después de que este documento sea fusionado en `dev` y por una
persona distinta al autor de la planificación.
