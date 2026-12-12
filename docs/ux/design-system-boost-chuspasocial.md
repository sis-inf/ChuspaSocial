# Design System de Boost para ChuspaSocial

## 1. Objetivo

Este documento establece las reglas visuales para los componentes de `local_chuspasocial` dentro de Moodle 4.5 y su tema Boost.

El objetivo es mantener una interfaz coherente, accesible y adaptable, reutilizando las clases de Bootstrap disponibles en Moodle y evitando estilos que afecten otras páginas del sitio.

## 2. Principios de diseño

- **Consistencia:** utilizar patrones visuales comunes para publicaciones, comentarios y fichas del marketplace.
- **Integración:** respetar los colores, tipografías y componentes proporcionados por el tema Boost.
- **Accesibilidad:** garantizar navegación por teclado, etiquetas comprensibles y contraste suficiente.
- **Responsividad:** adaptar los componentes a pantallas móviles, tabletas y escritorio.
- **Aislamiento:** limitar los estilos propios al espacio visual de ChuspaSocial.

## 3. Uso de Bootstrap y Boost

Se deben priorizar las clases existentes de Bootstrap utilizadas por las plantillas del plugin.

| Necesidad                 | Clases recomendadas                                       |
| ------------------------- | --------------------------------------------------------- |
| Contenedores de contenido | `container`, `row`, `col-*`                               |
| Tarjetas                  | `card`, `card-body`, `card-title`, `card-text`            |
| Distribución              | `d-flex`, `flex-wrap`, `align-items-center`               |
| Espaciado                 | `m-*`, `mt-*`, `mb-*`, `p-*`                              |
| Texto secundario          | `text-muted`, `small`                                     |
| Botones                   | `btn`, `btn-primary`, `btn-secondary`, `btn-link`         |
| Etiquetas                 | `badge`, `badge-info`, `badge-success`, `badge-secondary` |
| Imágenes                  | `img-fluid`, `rounded`, `rounded-circle`                  |

Las clases deben utilizarse de acuerdo con su propósito semántico. No se deben crear variantes visuales innecesarias cuando Boost ya proporciona una solución equivalente.

## 4. Componentes reutilizables

### 4.1. Tarjeta de publicación

Referencia: `src/templates/post.mustache`.

La publicación se representa mediante un elemento `article` con las clases `card` y `post-item`.

**Anatomía:**

1. Contenedor principal: `card`.
2. Contenido interno: `card-body`.
3. Información del autor: imagen circular, nombre y fecha.
4. Contenido de la publicación: `card-text`.
5. Etiquetas: `badge badge-info`.
6. Imágenes adjuntas: `img-fluid` y `rounded`.
7. Acciones: botones para reaccionar y reportar.
8. Comentarios: plantilla reutilizable de comentarios.

**Reglas:**

- Mantener visible la identidad del autor y la fecha.
- Utilizar `text-muted` para información secundaria.
- Mantener las acciones claramente identificables.
- No eliminar los atributos `data-action` ni `data-postid`, porque son utilizados por JavaScript.
- Conservar la estructura y las clases requeridas por los módulos AMD.

### 4.2. Anuncios oficiales

Los anuncios oficiales utilizan la misma estructura de tarjeta de publicación, pero incorporan la clase `local-chuspasocial-announcement`.

Esta clase proporciona:

- Borde izquierdo con el color principal del tema.
- Fondo suave.
- Texto con contraste adecuado.
- Identificación textual de "Anuncio oficial".

No se debe depender exclusivamente del color para distinguir un anuncio. La identificación textual y el icono deben permanecer disponibles.

### 4.3. Ficha del marketplace

Referencia: `src/templates/listing.mustache`.

La ficha de un libro utiliza el componente `card`.

**Anatomía:**

1. Imagen del libro mediante `card-img-top`.
2. Imagen alternativa cuando no existe fotografía.
3. Título mediante `card-title`.
4. Autor mediante `card-subtitle`.
5. Precio destacado.
6. Asignaturas relacionadas mediante badges.
7. Estado de disponibilidad.

**Estados:**

| Estado     | Clase                   |
| ---------- | ----------------------- |
| Disponible | `badge badge-success`   |
| Vendido    | `badge badge-secondary` |
| Asignatura | `badge badge-info`      |

El estado debe comunicarse mediante texto y no únicamente mediante color. La ficha debe conservar una estructura clara incluso cuando no tenga fotografía.

### 4.4. Etiquetas y badges

Los badges permiten identificar información complementaria sin competir visualmente con el contenido principal.

Se utilizarán para:

- Etiquetas de publicaciones.
- Asignaturas relacionadas con libros.
- Disponibilidad de publicaciones del marketplace.
- Estados informativos.

Se recomienda mantener textos breves, legibles y descriptivos. No se deben utilizar badges como sustitutos de títulos o mensajes importantes.

## 5. Estados vacíos

Referencia: `src/templates/wall.mustache`.

Cuando no existen publicaciones, se muestra un mensaje mediante la región `wall-empty`.

Reglas visuales:

- Mostrar un mensaje claro y breve.
- Utilizar `text-muted` para mantener una jerarquía secundaria.
- Mantener el mensaje dentro del contenedor de publicaciones.
- No presentar un espacio vacío sin explicación.
- Si existe una acción disponible para crear contenido, debe mostrarse como una acción independiente y claramente identificada.

El estado vacío no debe confundirse con un error de carga.

## 6. Responsividad

Los componentes deben adaptarse al ancho disponible sin provocar desplazamiento horizontal.

| Dispositivo | Comportamiento esperado                                              |
| ----------- | -------------------------------------------------------------------- |
| Móvil       | Contenido en una columna, imágenes adaptables y acciones accesibles. |
| Tableta     | Distribución flexible según el espacio disponible.                  |
| Escritorio  | Aprovechar el espacio disponible manteniendo una lectura ordenada.   |

Reglas generales:

- Utilizar las clases de distribución de Bootstrap.
- Aplicar `flex-wrap` cuando los elementos puedan exceder el ancho disponible.
- Utilizar `img-fluid` para imágenes que deban adaptarse al contenedor.
- Evitar anchos fijos innecesarios.
- Mantener títulos, precios y acciones legibles en pantallas pequeñas.
- No ocultar información esencial en dispositivos móviles.

## 7. Convenciones para CSS propio

Los estilos específicos deben mantenerse en `src/styles.css`.

El selector principal de aislamiento es:

```css
.local-chuspasocial
```

Las clases específicas deben utilizar el prefijo:

```css
.local-chuspasocial-*
```

Ya existe una regla específica para anuncios oficiales:

```css
.local-chuspasocial-announcement
```

También existe un indicador de foco mediante `:focus-visible` para elementos con la clase `local-chuspasocial`.

**Reglas obligatorias:**

- No utilizar selectores globales como `body`, `h1`, `a` o `button` para modificar estilos generales del sitio.
- No sobrescribir globalmente las clases de Bootstrap.
- Evitar `!important`, salvo que exista una justificación técnica documentada.
- No duplicar estilos que Boost ya proporciona.
- Mantener los estilos limitados al componente o contenedor de ChuspaSocial.
- No modificar las clases ni los atributos que requieren las plantillas y los módulos JavaScript.

## 8. Accesibilidad y contraste WCAG AA

Los componentes deben cumplir las recomendaciones de accesibilidad WCAG 2.1 nivel AA.

| Elemento                         | Criterio                                              |
| -------------------------------- | ----------------------------------------------------- |
| Texto normal                     | Contraste mínimo de 4.5:1                             |
| Texto grande                     | Contraste mínimo de 3:1                               |
| Controles e indicadores visuales | Contraste mínimo de 3:1 respecto a colores adyacentes |
| Navegación por teclado           | Todos los controles interactivos deben ser accesibles |
| Foco                             | Debe existir un indicador visible                     |
| Imágenes informativas            | Deben contar con texto alternativo adecuado           |
| Estados                          | No deben comunicarse únicamente mediante color        |

Además:

- Los botones deben tener nombres accesibles.
- Los controles deben conservar sus atributos `aria-label` y `aria-pressed` cuando correspondan.
- Los elementos interactivos deben tener un área de interacción cómoda.
- Los mensajes importantes deben ser comprensibles sin depender de iconos.
- Se debe comprobar el contraste con los colores reales del tema Boost, incluidos sus posibles cambios de configuración.

## 9. Mantenimiento y evolución

Antes de incorporar un nuevo componente visual:

1. Comprobar si Boost ya ofrece una clase o componente equivalente.
2. Revisar las plantillas existentes en `src/templates/`.
3. Reutilizar las convenciones de estructura y espaciado.
4. Añadir CSS propio únicamente cuando sea necesario.
5. Verificar que los estilos no afecten otras páginas de Moodle.
6. Comprobar la visualización en móvil y escritorio.
7. Revisar el contraste y la navegación por teclado.

Cualquier cambio en la estructura de una plantilla debe conservar los atributos y clases que utilizan los módulos JavaScript.

## 10. Referencias del proyecto

- `src/styles.css`: estilos locales y reglas de aislamiento.
- `src/templates/post.mustache`: tarjeta de publicación y anuncios oficiales.
- `src/templates/listing.mustache`: ficha del marketplace.
- `src/templates/wall.mustache`: muro y estado vacío.
- `src/templates/comments.mustache`: estructura de comentarios.

Este documento funciona como referencia para mantener una interfaz coherente con Moodle Boost, accesible y aislada del resto del sitio.
