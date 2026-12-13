# Plan de pruebas manuales: creación, edición y detalle de anuncios en el marketplace

## 1. Objetivo y alcance

### 1.1. Objetivo

Planificar las pruebas manuales del ciclo de un anuncio de libro en el marketplace de ChuspaSocial (alta, edición,
cambio de estado, contacto con el vendedor y detalle), basadas en el comportamiento vigente en `dev`.

### 1.2. Archivos revisados

- `src/listing_edit.php`: alta (`/local/chuspasocial/listing_edit.php`) y edición (`?id=ID_ANUNCIO`) del anuncio.
- `src/classes/form/listing_form.php`: campos y validación del precio.
- `src/listing.php`: detalle del anuncio, botones **Editar**, **Marcar como vendido** y **Contactar al vendedor**.
- `src/classes/local/listing_service.php`: `create_listing()`, `update_listing()`, `set_courses()`, `mark_sold()`,
  `can_manage()` y `get_for_my_courses()`.

### 1.3. Funcionalidades incluidas

- Alta de un libro desde **Publicar libro** en `/local/chuspasocial/marketplace.php`, con precio válido y materias
  asociadas.
- Detalle del anuncio: título, **Autor del libro**, **Precio**, vendedor, fotos, descripción, **Materias** y contacto
  externo.
- Edición por el propietario y bloqueo de la edición a terceros (botón oculto y URL directa).
- Cambio de estado de disponible a vendido con **Marcar como vendido**.
- Validación del precio: 0, negativo, no numérico y más de dos decimales.
- Contacto con el vendedor por la mensajería de Moodle (**Contactar al vendedor**).

### 1.4. Fuera del alcance

- Búsqueda en el marketplace, moderación y ocultación de anuncios reportados.
- Eliminación de anuncios (`delete_listing()`).
- Configuración de la moneda y del marketplace (`enablemarketplace`).
- Pruebas automatizadas (PHPUnit y Behat).

### 1.5. Comportamientos de `dev` a tener en cuenta

- `can_manage()` permite editar y marcar como vendido al **autor** y a cualquier usuario con
  `local/chuspasocial:moderate` (el administrador del sitio).
- El estado solo pasa de **disponible** a **vendido**: no hay control para volver a disponible.
- En el formulario, el selector de materias usa la etiqueta estándar de Moodle **Cursos**; en el detalle aparece como
  **Materias**.

## 2. Entorno y precondiciones

### 2.1. Entorno requerido

- Plataforma: Moodle 4.5 LTS.
- PHP: versión 8.1, 8.2 u 8.3.
- Base de datos: MariaDB o PostgreSQL.
- Ubicación del plugin: `moodle/local/chuspasocial`.
- JavaScript: modo desarrollador habilitado o archivos AMD compilados (el selector de materias es un autocompletado).
- Plugin `local_chuspasocial` instalado, con el marketplace habilitado.
- Mensajería de Moodle habilitada (`messaging`), para el contacto con el vendedor.
- Navegador: versión actualizada de Chrome, Firefox o equivalente.

### 2.2. Cuentas de prueba

| Usuario | Nombre de usuario propuesto | Función |
| --- | --- | --- |
| Administrador | `admin_soc` | Moderador: puede editar anuncios ajenos según `can_manage()`. |
| Docente | `docente_soc` | Inscrito en `CURSO_SOC_A`; ve el anuncio en la pestaña de sus materias. |
| Estudiante 1 | `estudiante_soc1` | Vendedor: crea y edita el anuncio; inscrito en `CURSO_SOC_A`. |
| Estudiante 2 | `estudiante_soc2` | Tercero inscrito solo en `CURSO_SOC_B`; comprador e intento de edición ajena. |
| Invitado | Acceso de invitado | Comprobar que no accede al marketplace. |

### 2.3. Datos de prueba

- Crear los cursos `CURSO_SOC_A` (nombre completo `Cálculo I`) y `CURSO_SOC_B` e inscribir las cuentas como indica
  la tabla anterior.
- Preparar una imagen `portada.jpg` de menos de 1 MB para el campo **Fotos**.
- Anotar el ID real del anuncio creado en SOC-MKT-01 (`ID_ANUNCIO`): aparece en la URL `listing.php?id=...` tras
  guardarlo.
- Anotar el ID de usuario de `estudiante_soc1` (`ID_VENDEDOR`).

### 2.4. Consideraciones previas

- Los casos usan el anuncio de SOC-MKT-01 y se ejecutan en orden numérico; SOC-MKT-09 lo marca como vendido, así que
  los casos de precio (SOC-MKT-10 a SOC-MKT-13) usan el formulario de alta.
- El separador decimal con que se muestra el precio depende del idioma activo de Moodle.

## 3. Casos de prueba

### SOC-MKT-01. Alta de un libro con precio válido y materia asociada

**Tipo:** Válido.

**Escenario:** el vendedor publica un libro asociado a una de sus materias.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Cálculo de una variable`.
- **Autor:** `James Stewart`.
- **Descripción:** `Séptima edición, en buen estado.`
- **Precio:** `45.50`.
- **Cursos:** `Cálculo I`.
- **Fotos:** `portada.jpg`.
- **Contacto:** vacío.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_soc1` y abrir `/local/chuspasocial/marketplace.php`.
2. Pulsar **Publicar libro** y comprobar que la página tiene el encabezado **Publicar libro**.
3. Completar los campos con los datos de entrada.
4. Pulsar **Guardar cambios**.

**Resultado esperado verificable:**
La página pasa a `/local/chuspasocial/listing.php?id=ID_ANUNCIO` con la notificación `Cambios guardados`. El detalle
muestra el título `Cálculo de una variable`, `Autor del libro: James Stewart`, el precio `45.50` (con el separador
decimal del idioma) y la línea `Materias: Cálculo I`.

### SOC-MKT-02. Visualización del detalle por otro usuario

**Tipo:** Válido.

**Escenario:** un comprador abre el detalle del anuncio.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc2`.
- Ruta: `/local/chuspasocial/listing.php?id=ID_ANUNCIO`.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_soc2`.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
Se muestran el título, `Autor del libro: James Stewart`, el precio, la línea `Usuario:` seguida del nombre completo
de `estudiante_soc1` (vendedor), la sección **Fotos** con `portada.jpg`, la descripción `Séptima edición, en buen estado.`, la
línea `Materias: Cálculo I` y el botón **Contactar al vendedor**. No aparecen los botones **Editar** ni
**Marcar como vendido**.

### SOC-MKT-03. El anuncio aparece en la pestaña de materias de un inscrito

**Tipo:** Válido.

**Escenario:** un usuario inscrito en la materia del anuncio lo encuentra en el marketplace.

**Datos de entrada concretos:**

- Usuarios: `docente_soc` (inscrito en `CURSO_SOC_A`) y `estudiante_soc2` (solo en `CURSO_SOC_B`).
- Ruta: `/local/chuspasocial/marketplace.php`.

**Pasos de ejecución:**

1. Con `docente_soc`, abrir el marketplace en la pestaña **Mis cursos**.
2. Repetir con `estudiante_soc2`.

**Resultado esperado verificable:**
`docente_soc` ve `Cálculo de una variable` en la lista. `estudiante_soc2` no lo ve en **Mis cursos**, porque el
anuncio solo está asociado a `CURSO_SOC_A`.

### SOC-MKT-04. Edición por el propietario

**Tipo:** Válido.

**Escenario:** el vendedor cambia el título y el precio de su anuncio.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Cálculo de una variable (7.ª ed.)`.
- **Precio:** `40`.

**Pasos de ejecución:**

1. Con `estudiante_soc1`, abrir `/local/chuspasocial/listing.php?id=ID_ANUNCIO` y pulsar **Editar**.
2. Comprobar que el formulario aparece precargado con los datos de SOC-MKT-01 (incluido `Cálculo I` en **Cursos**).
3. Cambiar **Título** y **Precio** por los datos de entrada y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
Vuelve al detalle con la notificación `Cambios guardados`; el título es `Cálculo de una variable (7.ª ed.)`, el precio
`40.00` (con el separador decimal del idioma) y el resto de los datos no cambia.

### SOC-MKT-05. Bloqueo de la edición a un tercero

**Tipo:** Inválido.

**Escenario:** un usuario que no es el autor ni moderador intenta editar el anuncio.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc2`.
- Ruta: `/local/chuspasocial/listing_edit.php?id=ID_ANUNCIO`.

**Pasos de ejecución:**

1. Con `estudiante_soc2`, abrir el detalle `/local/chuspasocial/listing.php?id=ID_ANUNCIO` y comprobar que no hay
   botón **Editar**.
2. Abrir directamente la ruta de los datos de entrada.

**Resultado esperado verificable:**
En el paso 2 Moodle muestra un error de permisos (`nopermissions`) y no muestra el formulario. El anuncio no cambia.

### SOC-MKT-06. Edición por un moderador

**Tipo:** Válido.

**Escenario:** el administrador edita un anuncio ajeno, como permite `can_manage()`.

**Datos de entrada concretos:**

- Usuario: `admin_soc`.
- **Descripción:** `Séptima edición, en buen estado. Revisado por moderación.`

**Pasos de ejecución:**

1. Con `admin_soc`, abrir `/local/chuspasocial/listing.php?id=ID_ANUNCIO` y comprobar que aparece **Editar**.
2. Pulsar **Editar**, cambiar la descripción y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
Vuelve al detalle con `Cambios guardados` y la nueva descripción. El vendedor sigue siendo `estudiante_soc1`.

### SOC-MKT-07. Contacto con el vendedor por mensajería

**Tipo:** Válido.

**Escenario:** un comprador escribe al vendedor desde el detalle.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc2`.
- Mensaje: `Hola, ¿el libro sigue disponible?`

**Pasos de ejecución:**

1. Con `estudiante_soc2`, abrir el detalle del anuncio y pulsar **Contactar al vendedor**.
2. Comprobar que la URL es `/message/index.php?id=ID_VENDEDOR`.
3. Enviar el mensaje de los datos de entrada.
4. Iniciar sesión con `estudiante_soc1` y abrir la mensajería.

**Resultado esperado verificable:**
Se abre la conversación con `estudiante_soc1` y, en el paso 4, el vendedor ve el mensaje
`Hola, ¿el libro sigue disponible?` de `estudiante_soc2`.

### SOC-MKT-08. El vendedor no ve el botón de contacto

**Tipo:** Borde.

**Escenario:** el propio vendedor abre su anuncio.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Ruta: `/local/chuspasocial/listing.php?id=ID_ANUNCIO`.

**Pasos de ejecución:**

1. Con `estudiante_soc1`, abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
No aparece **Contactar al vendedor**; sí aparecen **Editar** y **Marcar como vendido**.

### SOC-MKT-09. Cambio de estado de disponible a vendido

**Tipo:** Válido.

**Escenario:** el vendedor marca el libro como vendido.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- Anuncio: `ID_ANUNCIO` (disponible).

**Pasos de ejecución:**

1. Con `estudiante_soc1`, abrir el detalle del anuncio y pulsar **Marcar como vendido**.
2. Recargar el detalle.
3. Con `docente_soc`, abrir el marketplace en la pestaña **Mis cursos**.

**Resultado esperado verificable:**
En el paso 1 aparece la notificación `Cambios guardados`. En el paso 2 ya no se muestra **Marcar como vendido** y no
existe ningún control para volver a **disponible**. En el paso 3, el anuncio ya no aparece en **Mis cursos**, que
solo lista anuncios disponibles.

### SOC-MKT-10. Precio 0

**Tipo:** Inválido.

**Escenario:** se intenta publicar un libro gratis con precio 0.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Álgebra lineal`; **Autor:** `Grossman`; **Precio:** `0`.

**Pasos de ejecución:**

1. Abrir **Publicar libro**, completar los datos de entrada y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
El formulario no se guarda y muestra junto a **Precio** el error `Introduce un precio válido.`.

### SOC-MKT-11. Precio negativo

**Tipo:** Inválido.

**Escenario:** se intenta publicar con un precio negativo.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Álgebra lineal`; **Autor:** `Grossman`; **Precio:** `-10`.

**Pasos de ejecución:**

1. Abrir **Publicar libro**, completar los datos de entrada y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
El formulario no se guarda y muestra el error `Introduce un precio válido.`. No se crea ningún anuncio.

### SOC-MKT-12. Precio no numérico

**Tipo:** Inválido.

**Escenario:** el precio contiene texto o coma decimal.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Álgebra lineal`; **Autor:** `Grossman`.
- **Precio:** primero `abc`, luego `10,50`.

**Pasos de ejecución:**

1. Abrir **Publicar libro**, completar con **Precio** `abc` y pulsar **Guardar cambios**.
2. Cambiar **Precio** por `10,50` y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
En ambos pasos el formulario no se guarda y muestra `Introduce un precio válido.`: el precio solo acepta dígitos con
punto decimal.

### SOC-MKT-13. Límites del formato del precio

**Tipo:** Borde.

**Escenario:** precios con tres decimales y el mínimo positivo.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** `Álgebra lineal`; **Autor:** `Grossman`.
- **Precio:** primero `10.999`, luego `0.01`.

**Pasos de ejecución:**

1. Abrir **Publicar libro**, completar con **Precio** `10.999` y pulsar **Guardar cambios**.
2. Cambiar **Precio** por `0.01` y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
Con `10.999` se muestra `Introduce un precio válido.` (más de dos decimales). Con `0.01` el anuncio se guarda y el
detalle muestra el precio `0.01` (con el separador decimal del idioma).

### SOC-MKT-14. Campos obligatorios vacíos

**Tipo:** Inválido.

**Escenario:** se intenta publicar sin título.

**Datos de entrada concretos:**

- Usuario: `estudiante_soc1`.
- **Título:** vacío; **Autor:** `Grossman`; **Precio:** `20`.

**Pasos de ejecución:**

1. Abrir **Publicar libro**, completar los datos de entrada y pulsar **Guardar cambios**.

**Resultado esperado verificable:**
El formulario no se guarda y marca **Título** como campo obligatorio (con JavaScript habilitado, el aviso aparece sin
enviar la página). No se crea ningún anuncio.

### SOC-MKT-15. Acceso como invitado

**Tipo:** Inválido.

**Escenario:** un invitado intenta ver el detalle del anuncio y publicar uno.

**Datos de entrada concretos:**

- Usuario: acceso de invitado.
- Rutas: `/local/chuspasocial/listing.php?id=ID_ANUNCIO` y `/local/chuspasocial/listing_edit.php`.

**Pasos de ejecución:**

1. Cerrar sesión y entrar como invitado.
2. Abrir las dos rutas de los datos de entrada.

**Resultado esperado verificable:**
En ninguna de las dos rutas se muestra el detalle ni el formulario: en ambas Moodle muestra el error de permisos
(`nopermissions`), porque la capacidad `local/chuspasocial:viewmarketplace` solo se concede al rol **Usuario
autenticado** y el invitado no lo tiene.

## 4. Plantilla de registro de resultados

Completar esta tabla durante la ejecución de las pruebas manuales. No registrar resultados como aprobados sin haber
ejecutado el caso y obtenido evidencia.

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-MKT-01 | | | | |
| SOC-MKT-02 | | | | |
| SOC-MKT-03 | | | | |
| SOC-MKT-04 | | | | |
| SOC-MKT-05 | | | | |
| SOC-MKT-06 | | | | |
| SOC-MKT-07 | | | | |
| SOC-MKT-08 | | | | |
| SOC-MKT-09 | | | | |
| SOC-MKT-10 | | | | |
| SOC-MKT-11 | | | | |
| SOC-MKT-12 | | | | |
| SOC-MKT-13 | | | | |
| SOC-MKT-14 | | | | |
| SOC-MKT-15 | | | | |

**Nota:** la ejecución de estos casos debe realizarse después de que este documento sea fusionado en `dev` y por una
persona distinta al autor de la planificación.
