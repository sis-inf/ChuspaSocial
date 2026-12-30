# Plan de pruebas manuales: configuración administrativa y permisos por rol

## 1. Objetivo y alcance

### 1.1. Objetivo

Planificar las pruebas manuales de la configuración administrativa de ChuspaSocial y de la matriz de permisos por rol
(administrador, docente, estudiante e invitado), basadas en el comportamiento vigente en `dev`.

### 1.2. Archivos revisados

- `src/settings.php`: página de ajustes `local_chuspasocial` (solo se agrega al árbol de administración cuando el
  usuario tiene `$hassiteconfig`).
- `src/db/access.php`: capabilities del plugin y roles que las reciben por defecto.
- `src/marketplace.php`: exige `local/chuspasocial:viewmarketplace` y muestra una notificación si `enablemarketplace`
  está desactivado.
- `src/moderation.php`: exige `local/chuspasocial:moderate`.
- Para los efectos de `view` y `post`: `src/index.php`, `src/course.php`, `src/profile.php`, `src/lib.php` (enlace
  **Muro** del curso) y `src/classes/local/hook_callbacks.php` (enlaces **ChuspaSocial** y **Libros** de la navegación
  principal).

### 1.3. Funcionalidades incluidas

- Ajustes en **Administración del sitio → Plugins → Plugins locales → ChuspaSocial**
  (`/admin/settings.php?section=local_chuspasocial`).
- Activar y desactivar `enablemarketplace` (**Habilitar el mercado**) y su efecto en `/local/chuspasocial/marketplace.php`,
  `listing.php`, `listing_edit.php` y el enlace **Libros**.
- Acceso a los ajustes y a `/local/chuspasocial/moderation.php` como administrador, docente, estudiante e invitado.
- Revocar `local/chuspasocial:post` y `local/chuspasocial:view` en el rol **Usuario autenticado**.

### 1.4. Fuera del alcance

- El contenido de los ajustes `currency`, `postsperpage`, `maxpostlength` y `maxpostimages` (solo se comprueba que
  existan).
- La acción **Ocultar contenido** de la moderación y el resto de capabilities (`comment`, `react`, `follow`,
  `report`, `postannouncement`, `createlisting`).
- Pruebas automatizadas (PHPUnit y Behat).

### 1.5. Comportamientos de `dev` a tener en cuenta

- `view`, `viewmarketplace` y `post` se dan por defecto al rol **Usuario autenticado** (arquetipo `user`); `post`
  también a **Estudiante**, **Profesor sin permiso de edición** y **Profesor**. El invitado no tiene ninguna.
- `moderate` solo la tiene el arquetipo **Gestor** (`manager`); el administrador del sitio la tiene por ser
  administrador.
- Para quien no es administrador, la página de ajustes no existe en el árbol de administración, así que Moodle
  responde `Section error!` (y no `Access denied`).
- `course.php` muestra el formulario si el usuario tiene `post` en el contexto del curso, donde también cuenta el rol
  **Estudiante**; `index.php` lo mira en el contexto del sistema, donde solo cuenta **Usuario autenticado**.
- El enlace **ChuspaSocial** de la navegación principal se muestra a cualquier usuario autenticado que no sea
  invitado, sin mirar `view`.
- `course.php` no comprueba `view`: solo exige estar inscrito en el curso.

## 2. Entorno y precondiciones

### 2.1. Entorno requerido

- Plataforma: Moodle 4.5 LTS.
- PHP: versión 8.1, 8.2 u 8.3.
- Base de datos: MariaDB o PostgreSQL.
- Ubicación del plugin: `moodle/local/chuspasocial`.
- JavaScript: modo desarrollador habilitado o archivos AMD compilados.
- Plugin `local_chuspasocial` instalado, con el marketplace habilitado (valor por defecto).
- Acceso de invitados activado: **Administración del sitio → Plugins → Autenticación → Gestionar la autenticación →
  Botón de acceso como invitado = Mostrar**.
- Idioma de la interfaz: español. Los mensajes de error del núcleo de Moodle se citan en inglés; si el paquete de
  idioma español está instalado aparecen traducidos.

### 2.2. Cuentas de prueba

| Usuario | Nombre de usuario propuesto | Función |
| --- | --- | --- |
| Administrador | `admin` | Administrador del sitio. |
| Docente | `docente_cfg` | Rol **Profesor** en `CURSO_CFG_A`. |
| Estudiante 1 | `estudiante_cfg1` | Rol **Estudiante** en `CURSO_CFG_A`. |
| Estudiante 2 | `estudiante_cfg2` | Rol **Estudiante** en `CURSO_CFG_B`. |
| Invitado | Botón **Acceder como invitado** | Sin cuenta. |

### 2.3. Datos de prueba

- Crear los cursos `CURSO_CFG_A` y `CURSO_CFG_B` y matricular las cuentas como indica la tabla anterior.
- Anotar el ID real de `CURSO_CFG_A` (`ID_CURSO_A`).
- Con `estudiante_cfg1`, crear un anuncio cualquiera en el marketplace y anotar su ID (`ID_ANUNCIO`).
- Los cambios de permisos se hacen en **Administración del sitio → Usuarios → Permisos → Definir roles → Usuario
  autenticado → Editar**, pulsando **Mostrar avanzados** (sin eso no aparece la opción **Prohibir**) y buscando la
  capability por su nombre.

## 3. Insumos embebidos listos para copiar

### 3.1. Rutas

```text
/admin/settings.php?section=local_chuspasocial
/local/chuspasocial/index.php
/local/chuspasocial/marketplace.php
/local/chuspasocial/listing.php?id=ID_ANUNCIO
/local/chuspasocial/listing_edit.php
/local/chuspasocial/moderation.php
/local/chuspasocial/course.php?id=ID_CURSO_A
```

### 3.2. Matriz de roles y pantallas esperada (configuración por defecto, marketplace habilitado)

| Pantalla o acción | Admin | Docente | Estudiante | Invitado |
| --- | --- | --- | --- | --- |
| Ajustes `/admin/settings.php?section=local_chuspasocial` | Ve el formulario | `Section error!` | `Section error!` | `Section error!` |
| `/local/chuspasocial/moderation.php` | Ve **Reportes abiertos** | Sin permiso (`moderate`) | Sin permiso (`moderate`) | Sin permiso (`moderate`) |
| `/local/chuspasocial/marketplace.php` | Ve el marketplace | Ve el marketplace | Ve el marketplace | Sin permiso (`viewmarketplace`) |
| Botón **Publicar libro** en el marketplace | Sí | Sí | Sí | — |
| `/local/chuspasocial/index.php` | Muro y formulario | Muro y formulario | Muro y formulario | Sin permiso (`view`) |
| Enlaces **ChuspaSocial** y **Libros** en la navegación principal | Sí | Sí | Sí | No |
| Enlace **Muro** en la navegación del curso | — | Sí (`CURSO_CFG_A`) | Sí (su curso) | — |

«Sin permiso (`cap`)» es la página de error de Moodle
`Sorry, but you do not currently have permissions to do that (<nombre de la capability>).`

## 4. Casos de prueba

### SOC-CFG-01. Ajustes del plugin como administrador

**Tipo:** Válido.

**Escenario:** el administrador abre la página de ajustes del plugin.

**Datos de entrada concretos:**

- Usuario: `admin`.
- Ruta: `/admin/settings.php?section=local_chuspasocial`.

**Pasos de ejecución:**

1. Iniciar sesión con `admin`.
2. Abrir **Administración del sitio → Plugins → Plugins locales → ChuspaSocial**.
3. Comprobar que la URL es la de los datos de entrada.

**Resultado esperado verificable:**
La página muestra cinco ajustes con sus valores por defecto: **Moneda** `BOB`, **Habilitar el mercado** marcado,
**Publicaciones por página** `20`, **Longitud máxima de las publicaciones** `2000` y **Número máximo de imágenes por
publicación** `4`.

### SOC-CFG-02. Desactivar el marketplace y ver la notificación

**Tipo:** Válido.

**Escenario:** con `enablemarketplace` desactivado, el marketplace muestra un aviso en lugar de los anuncios.

**Datos de entrada concretos:**

- Usuario que cambia el ajuste: `admin`; usuario que lo comprueba: `estudiante_cfg1`.
- **Habilitar el mercado:** desmarcado.

**Pasos de ejecución:**

1. Con `admin`, abrir la página de ajustes, desmarcar **Habilitar el mercado** y pulsar **Guardar cambios**.
2. Cerrar sesión e iniciar sesión con `estudiante_cfg1`.
3. Abrir `/local/chuspasocial/marketplace.php`.
4. Con `admin`, volver a marcar **Habilitar el mercado** y guardar.

**Resultado esperado verificable:**
La página muestra el encabezado **Marketplace** y una notificación informativa `El marketplace está deshabilitado.`
No aparecen el botón **Publicar libro**, las pestañas **Mis cursos** y **Buscar**, ni anuncios.

### SOC-CFG-03. Marketplace desactivado: enlace y páginas de anuncios

**Tipo:** Borde.

**Escenario:** con **Habilitar el mercado** desactivado, el resto de las entradas al marketplace también se cierran.

**Datos de entrada concretos:**

- Usuario: `estudiante_cfg1`.
- Rutas: `/local/chuspasocial/listing.php?id=ID_ANUNCIO` y `/local/chuspasocial/listing_edit.php`.

**Pasos de ejecución:**

1. Con `admin`, desmarcar **Habilitar el mercado** y guardar.
2. Con `estudiante_cfg1`, revisar la navegación principal.
3. Abrir `/local/chuspasocial/listing.php?id=ID_ANUNCIO`.
4. Abrir `/local/chuspasocial/listing_edit.php`.
5. Con `admin`, volver a marcar **Habilitar el mercado** y guardar.
6. Con `estudiante_cfg1`, recargar la página y repetir los pasos 2 y 3.

**Resultado esperado verificable:**

- Paso 2: aparece **ChuspaSocial**, pero no **Libros**.
- Pasos 3 y 4: página de error con el mensaje `El marketplace está deshabilitado.`
- Paso 6: vuelve a aparecer **Libros** y el anuncio `ID_ANUNCIO` se muestra con normalidad.

### SOC-CFG-04. Ajustes del plugin como docente

**Tipo:** Inválido.

**Escenario:** un docente sin permisos de administración intenta abrir los ajustes por URL directa.

**Datos de entrada concretos:**

- Usuario: `docente_cfg`.
- Ruta: `/admin/settings.php?section=local_chuspasocial`.

**Pasos de ejecución:**

1. Iniciar sesión con `docente_cfg`.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
Moodle muestra la página de error `Section error!` y no aparece ningún ajuste de ChuspaSocial. La navegación principal no
muestra **Administración del sitio**.

### SOC-CFG-05. Ajustes y moderación como estudiante

**Tipo:** Inválido.

**Escenario:** un estudiante intenta abrir los ajustes y la moderación por URL directa.

**Datos de entrada concretos:**

- Usuario: `estudiante_cfg1`.
- Rutas: `/admin/settings.php?section=local_chuspasocial` y `/local/chuspasocial/moderation.php`.

**Pasos de ejecución:**

1. Iniciar sesión con `estudiante_cfg1`.
2. Abrir `/admin/settings.php?section=local_chuspasocial`.
3. Abrir `/local/chuspasocial/moderation.php`.

**Resultado esperado verificable:**

- Paso 2: página de error `Section error!`.
- Paso 3: página de error
  `Sorry, but you do not currently have permissions to do that (Moderar publicaciones y comentarios).`; no se ve la
  tabla de reportes.

### SOC-CFG-06. Acceso como invitado

**Tipo:** Inválido.

**Escenario:** el invitado no tiene ninguna capability del plugin.

**Datos de entrada concretos:**

- Usuario: botón **Acceder como invitado** de la página de acceso.
- Rutas: `/local/chuspasocial/index.php`, `/local/chuspasocial/marketplace.php`,
  `/local/chuspasocial/moderation.php` y `/admin/settings.php?section=local_chuspasocial`.

**Pasos de ejecución:**

1. Cerrar sesión y entrar con **Acceder como invitado**.
2. Revisar la navegación principal.
3. Abrir, una por una, las cuatro rutas de los datos de entrada.

**Resultado esperado verificable:**

- Paso 2: no aparecen los enlaces **ChuspaSocial** ni **Libros**.
- `index.php`: error de permisos `(Ver ChuspaSocial)`.
- `marketplace.php`: error de permisos `(Ver el marketplace)`.
- `moderation.php`: error de permisos `(Moderar publicaciones y comentarios)`.
- Ajustes: página de error `Section error!`.

### SOC-CFG-07. Moderación como administrador

**Tipo:** Válido.

**Escenario:** el administrador abre la página de moderación.

**Datos de entrada concretos:**

- Usuario: `admin`.
- Ruta: `/local/chuspasocial/moderation.php`.

**Pasos de ejecución:**

1. Iniciar sesión con `admin`.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
La página muestra el encabezado **Reportes abiertos** y, si no hay reportes, la notificación `Nothing to display`
(o su traducción); si los hay, una tabla con las columnas de contenido, motivo, usuario, fecha y acciones, con el botón
**Ocultar contenido** en cada fila.

### SOC-CFG-08. Moderación como docente

**Tipo:** Inválido.

**Escenario:** el rol **Profesor** no tiene `local/chuspasocial:moderate`.

**Datos de entrada concretos:**

- Usuario: `docente_cfg`.
- Ruta: `/local/chuspasocial/moderation.php`.

**Pasos de ejecución:**

1. Iniciar sesión con `docente_cfg`.
2. Abrir la ruta de los datos de entrada.

**Resultado esperado verificable:**
Página de error
`Sorry, but you do not currently have permissions to do that (Moderar publicaciones y comentarios).`

### SOC-CFG-09. Docente con rol Gestor en el sistema

**Tipo:** Borde.

**Escenario:** al asignar el rol **Gestor** en el contexto del sistema, el docente obtiene `moderate`, pero no los
ajustes del sitio.

**Datos de entrada concretos:**

- Usuario: `docente_cfg`.
- Asignación: **Administración del sitio → Usuarios → Permisos → Asignar roles de sistema → Gestor** →
  `docente_cfg`.

**Pasos de ejecución:**

1. Con `admin`, asignar el rol **Gestor** de sistema a `docente_cfg`.
2. Iniciar sesión con `docente_cfg` y abrir `/local/chuspasocial/moderation.php`.
3. Abrir `/admin/settings.php?section=local_chuspasocial`.
4. Con `admin`, quitar el rol **Gestor** de sistema a `docente_cfg` y repetir el paso 2.

**Resultado esperado verificable:**

- Paso 2: se ve la página **Reportes abiertos**.
- Paso 3: `Section error!` (el Gestor no tiene `moodle/site:config`).
- Paso 4: vuelve el error de permisos `(Moderar publicaciones y comentarios)`.

### SOC-CFG-10. Prohibir `local/chuspasocial:post` en Usuario autenticado

**Tipo:** Borde.

**Escenario:** con `post` en **Prohibir**, nadie con el rol **Usuario autenticado** puede publicar, ni en el muro
general ni en el del curso.

**Datos de entrada concretos:**

- Rol: **Usuario autenticado**; capability `local/chuspasocial:post` (**Crear publicaciones**) = **Prohibir**.
- Usuario: `estudiante_cfg1`.

**Pasos de ejecución:**

1. Con `admin`, poner `local/chuspasocial:post` en **Prohibir** en **Usuario autenticado** y guardar.
2. Iniciar sesión con `estudiante_cfg1` y abrir `/local/chuspasocial/index.php`.
3. Abrir `/local/chuspasocial/course.php?id=ID_CURSO_A`.
4. Con `admin`, volver a poner `local/chuspasocial:post` en **Permitir** en **Usuario autenticado**.

**Resultado esperado verificable:**

- Paso 2: se ve el muro general con sus publicaciones, pero no el formulario para publicar.
- Paso 3: se ve el muro de `CURSO_CFG_A`, sin el formulario para publicar.

### SOC-CFG-11. `local/chuspasocial:post` sin establecer en Usuario autenticado

**Tipo:** Borde.

**Escenario:** con `post` en **No establecido** en **Usuario autenticado**, el estudiante pierde el formulario del
muro general, pero lo conserva en su curso porque el rol **Estudiante** también tiene `post`.

**Datos de entrada concretos:**

- Rol: **Usuario autenticado**; capability `local/chuspasocial:post` = **No establecido** (casilla desmarcada).
- Usuario: `estudiante_cfg1`.

**Pasos de ejecución:**

1. Con `admin`, dejar `local/chuspasocial:post` sin marcar en **Usuario autenticado** y guardar.
2. Iniciar sesión con `estudiante_cfg1` y abrir `/local/chuspasocial/index.php`.
3. Abrir `/local/chuspasocial/course.php?id=ID_CURSO_A`.
4. Con `admin`, volver a poner `local/chuspasocial:post` en **Permitir** en **Usuario autenticado**.

**Resultado esperado verificable:**

- Paso 2: el muro general se ve sin el formulario para publicar.
- Paso 3: el muro de `CURSO_CFG_A` muestra el formulario para publicar.
- Paso 4: el formulario vuelve a aparecer en `/local/chuspasocial/index.php`.

### SOC-CFG-12. Prohibir `local/chuspasocial:view` en Usuario autenticado

**Tipo:** Inválido.

**Escenario:** sin `view`, el usuario pierde el muro general, el perfil social y el enlace **Muro** del curso.

**Datos de entrada concretos:**

- Rol: **Usuario autenticado**; capability `local/chuspasocial:view` (**Ver ChuspaSocial**) = **Prohibir**.
- Usuario: `estudiante_cfg1`.
- Rutas: `/local/chuspasocial/index.php`, `/local/chuspasocial/profile.php` y la página del curso `CURSO_CFG_A`.

**Pasos de ejecución:**

1. Con `admin`, poner `local/chuspasocial:view` en **Prohibir** en **Usuario autenticado** y guardar.
2. Iniciar sesión con `estudiante_cfg1` y revisar la navegación principal.
3. Pulsar **ChuspaSocial** (abre `/local/chuspasocial/index.php`).
4. Abrir `/local/chuspasocial/profile.php`.
5. Entrar al curso `CURSO_CFG_A` y revisar su navegación.
6. Con `admin`, volver a poner `local/chuspasocial:view` en **Permitir** en **Usuario autenticado**.

**Resultado esperado verificable:**

- Paso 2: el enlace **ChuspaSocial** sigue apareciendo (el hook no mira `view`).
- Pasos 3 y 4: página de error de permisos `(Ver ChuspaSocial)`.
- Paso 5: el enlace **Muro** no aparece en la navegación del curso.
- Paso 6: `index.php` vuelve a mostrarse y el enlace **Muro** reaparece en el curso.

## 5. Plantilla de registro de resultados

| ID | Resultado real | Estado (Pasa/Falla/Bloqueado) | Evidencia | Bug (#) |
| --- | --- | --- | --- | --- |
| SOC-CFG-01 | | | | |
| SOC-CFG-02 | | | | |
| SOC-CFG-03 | | | | |
| SOC-CFG-04 | | | | |
| SOC-CFG-05 | | | | |
| SOC-CFG-06 | | | | |
| SOC-CFG-07 | | | | |
| SOC-CFG-08 | | | | |
| SOC-CFG-09 | | | | |
| SOC-CFG-10 | | | | |
| SOC-CFG-11 | | | | |
| SOC-CFG-12 | | | | |
