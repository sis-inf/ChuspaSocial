# Evaluación de impacto de privacidad (DPIA) de ChuspaSocial

| Campo | Valor |
| --- | --- |
| Versión | 1.0 |
| Fecha | 2026-12-08 |
| Issue | #1430 |
| Alcance | Plugin `local_chuspasocial` (muro social, comentarios, reacciones, reportes, seguimientos y marketplace de libros) |
| Documentos relacionados | `security/modelo-amenazas.md`, `docs/modelo-datos.md`, `docs/permisos.md`, `docs/adr/` |

> Los elementos marcados como **Propuesta** o **A validar** requieren aprobación de la institución responsable antes de considerarse vigentes.

## 1. Descripción del tratamiento

ChuspaSocial es una red social académica integrada en Moodle como plugin de tipo `local` (ADR-0001). Trata datos de personas con cuenta nominal en la plataforma para:

- Publicar y comentar en el muro general o en el muro de un curso.
- Reaccionar a publicaciones.
- Seguir usuarios y etiquetas.
- Publicar anuncios de libros en un marketplace, sin procesar pagos en línea (ADR-0004).
- Reportar contenido y moderarlo.
- Contactar a vendedores mediante la mensajería de Moodle (ADR-0006).

Los datos se almacenan en la base de datos de Moodle (ADR-0007) y se enlazan con el usuario mediante `userid`. El plugin no guarda contraseñas, direcciones IP ni datos de pago.

## 2. Base legal institucional (A validar)

| Tratamiento | Base propuesta | Justificación |
| --- | --- | --- |
| Cuenta, publicaciones, comentarios, reacciones y seguimientos | Misión educativa e interés legítimo de la institución | Son funciones de comunidad académica dentro de una plataforma que el usuario ya utiliza por su relación con la institución. |
| Reportes y moderación | Interés legítimo (seguridad de la comunidad) | Necesarios para prevenir acoso, spam y abuso. |
| Anuncios de libros y contacto externo | Consentimiento del usuario | El usuario decide publicar y, si lo desea, aportar un contacto externo opcional. |
| Mensajería entre comprador y vendedor | Ejecución de la función solicitada por el usuario | El usuario inicia el contacto mediante `core_message`. |

La institución debe confirmar la norma aplicable. Como referencia se toma la protección de la privacidad reconocida en la Constitución Política del Estado de Bolivia y los principios de la Moodle Privacy API (minimización, transparencia, acceso y supresión).

## 3. Inventario de datos personales por tabla

Fuente: `src/db/install.xml`. Los campos técnicos (`id`, `timecreated`, `timemodified`, `contentformat`) se omiten salvo que aporten un dato personal relevante.

### 3.1 `local_chuspasocial_post`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `userid` | Autor de la publicación | Identificador de usuario |
| `courseid` | Curso asociado (0 = muro general) | Contexto académico |
| `type` | Tipo de publicación | Operativo |
| `content` | Texto libre | Puede contener datos personales |
| `hidden` | Oculta por moderación | Operativo |

### 3.2 `local_chuspasocial_comment`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `postid` | Publicación comentada | Relación |
| `userid` | Autor del comentario | Identificador de usuario |
| `content` | Texto libre | Puede contener datos personales |
| `hidden` | Oculto por moderación | Operativo |

### 3.3 `local_chuspasocial_reaction`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `postid` | Publicación reaccionada | Relación |
| `userid` | Quién reacciona | Identificador de usuario |
| `type` | Tipo de reacción | Preferencia o interacción |

### 3.4 `local_chuspasocial_report`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `itemtype`, `itemid` | Contenido reportado | Relación |
| `reporterid` | Quién reporta | Identificador de usuario (sensible por riesgo de represalia) |
| `reason` | Motivo en texto libre | Puede contener datos personales |
| `status` | Estado del reporte | Operativo |
| `resolvedby` | Moderador que resolvió | Identificador de usuario |
| `timeresolved` | Fecha de resolución | Operativo |

### 3.5 `local_chuspasocial_follow`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `userid` | Quién sigue | Identificador de usuario |
| `itemtype` | `user` o `tag` | Operativo |
| `itemid` | Usuario o etiqueta seguida | Relación social e intereses |

### 3.6 `local_chuspasocial_listing`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `userid` | Vendedor | Identificador de usuario |
| `title`, `author` | Datos del libro | No personal |
| `description` | Texto libre | Puede contener datos personales |
| `price` | Precio solicitado | Comercial |
| `externalcontact` | Contacto externo del vendedor | **Dato personal directo** (teléfono, correo o red social) |
| `category`, `status`, `hidden` | Clasificación y estado | Operativo |

### 3.7 `local_chuspasocial_lstcourse`

| Campo | Dato | Clasificación |
| --- | --- | --- |
| `listingid` | Anuncio | Relación |
| `courseid` | Materia | Contexto académico |

No contiene `userid`. Es dato personal solo de forma indirecta, a través del anuncio al que pertenece.

### 3.8 Datos gestionados por subsistemas de Moodle

| Subsistema | Uso | Declarado en `provider.php` |
| --- | --- | --- |
| `core_tag` | Etiquetas de contenido (ADR-0005) | Sí |
| `core_files` | Fotos de libros | Sí |
| `core_message` | Contacto comprador-vendedor (ADR-0006) | No se observó enlace de subsistema |

## 4. Ciclo de retención (Propuesta)

No se encontró una política de retención aprobada. Se propone:

| Dato | Retención propuesta | Criterio de eliminación |
| --- | --- | --- |
| Publicaciones, comentarios y reacciones | Mientras exista la cuenta | Supresión al eliminar o anonimizar la cuenta, o por solicitud del titular |
| Seguimientos | Mientras exista la cuenta | Supresión con la cuenta |
| Anuncios | Mientras estén activos; los vendidos o retirados se eliminan a los 12 meses | Eliminación programada o por solicitud |
| `externalcontact` | Se borra al marcar el anuncio como vendido o retirado | Limpieza del campo |
| Reportes | 24 meses tras la resolución | Eliminación o anonimización de `reporterid` |
| Contenido ocultado por moderación | Hasta cierre del reporte asociado más 6 meses | Eliminación |

## 5. Derechos de los titulares

La implementación se apoya en la Moodle Privacy API mediante `src/classes/privacy/provider.php`, que implementa los métodos estándar:

| Derecho | Mecanismo | Método |
| --- | --- | --- |
| Información | Declaración de metadatos | `get_metadata()` |
| Acceso y portabilidad | Exportación de datos del usuario | `get_contexts_for_userid()`, `export_user_data()` |
| Supresión | Borrado por usuario o por contexto | `delete_data_for_user()`, `delete_data_for_all_users_in_context()` |
| Gestión masiva | Lista de usuarios por contexto | `get_users_in_context()`, `delete_data_for_users()` |

Las solicitudes se canalizan por las herramientas de privacidad de Moodle (solicitudes de datos de la administración del sitio).

## 6. Evaluación de riesgos

Escala: probabilidad (P) e impacto (I) de 1 a 3; puntuación = P x I (1-2 bajo, 3-4 medio, 6-9 alto).

### 6.1 Matriz antes y después de mitigaciones

| ID | Riesgo | Datos implicados | P | I | Inherente | Salvaguardas | P | I | Residual |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Doxxing: exposición de contacto o datos personales en contenido público | `externalcontact`, `content`, `description` | 3 | 3 | 9 (alto) | S1, S2, S4, S6 | 2 | 2 | 4 (medio) |
| R2 | Acoso mediante comentarios, reacciones o seguimientos | `comment`, `reaction`, `follow` | 3 | 3 | 9 (alto) | S2, S3, S4 | 2 | 2 | 4 (medio) |
| R3 | Filtración de contenido entre cursos | `post.courseid`, `lstcourse` | 2 | 3 | 6 (alto) | S1, S5 | 1 | 3 | 3 (medio) |
| R4 | Represalias contra quien reporta | `reporterid`, `reason` | 2 | 3 | 6 (alto) | S1, S3 | 1 | 3 | 3 (medio) |
| R5 | Retención excesiva de datos | Todas las tablas | 3 | 2 | 6 (alto) | S7 | 1 | 2 | 2 (bajo) |
| R6 | Supresión incompleta al atender un derecho | Tablas, `core_files`, `core_tag`, mensajes | 2 | 3 | 6 (alto) | S8, S9 | 1 | 3 | 3 (medio) |
| R7 | Perfilado por seguimientos y reacciones | `follow`, `reaction` | 2 | 2 | 4 (medio) | S1, S10 | 1 | 2 | 2 (bajo) |

### 6.2 Salvaguardas técnicas y vínculo con controles existentes

| ID | Salvaguarda | Vínculo |
| --- | --- | --- |
| S1 | Control de acceso por capacidades de Moodle y contexto de curso | `docs/permisos.md`, `security/modelo-amenazas.md` (Information Disclosure, Elevation of Privilege) |
| S2 | Moderación con ocultamiento (`hidden`) en publicaciones, comentarios y anuncios | Tablas `post`, `comment`, `listing` |
| S3 | Sistema de reportes con estados y trazabilidad del moderador | Tabla `report` |
| S4 | Contenido con formato y limpieza gestionados por Moodle | Campos `contentformat` y `descriptionformat` |
| S5 | Filtrado por `courseid` al listar contenido | Tabla `post` |
| S6 | Contacto externo opcional y contacto interno por mensajería de Moodle | ADR-0006 |
| S7 | Política de retención propuesta en la sección 4 | Esta evaluación |
| S8 | Proveedor de privacidad con exportación y supresión | `src/classes/privacy/provider.php` |
| S9 | Declaración de subsistemas `core_tag` y `core_files` | `src/classes/privacy/provider.php` |
| S10 | Etiquetas mediante la API de tags de Moodle, sin perfilado propio | ADR-0005 |

Otros ADR aplicables: ADR-0001 (plugin `local`, sin modificar el núcleo), ADR-0004 (sin pagos en línea, por lo que no se tratan datos financieros) y ADR-0007 (acceso a datos mediante `\core\persistent`).

## 7. Hallazgos y acciones recomendadas

| N.º | Hallazgo | Acción recomendada |
| --- | --- | --- |
| H1 | En `src/lang/es/local_chuspasocial.php` solo hay textos `privacy:metadata` para `post`, `comment`, `reaction` y `report`. No se observan para `follow`, `listing`, `core_tag` ni `core_files`. | Completar los textos en `lang/es` y `lang/en` en un issue aparte. Verificar también `lang/en`. |
| H2 | `local_chuspasocial_lstcourse` no está declarada en `get_metadata()`. | Confirmar si el borrado de un usuario elimina también sus vínculos `lstcourse` y documentar la decisión. |
| H3 | No se observa enlace de subsistema `core_message` en `provider.php`, aunque ADR-0006 usa la mensajería de Moodle. | Evaluar su declaración. |
| H4 | No existe política de retención aprobada. | Aprobar o ajustar la propuesta de la sección 4. |
| H5 | `externalcontact` es texto libre y puede exponer datos personales de forma pública. | Evaluar mostrarlo solo a usuarios autenticados y advertir al usuario al ingresarlo. |

## 8. Conclusión

El tratamiento es proporcionado para una red social académica, siempre que se mantengan las salvaguardas descritas y se atiendan los hallazgos H1 a H5. Con las mitigaciones, ningún riesgo queda en nivel alto. La evaluación debe revisarse cuando cambie el modelo de datos, se agreguen funciones (por ejemplo, mensajería propia) o se apruebe la política de retención.
