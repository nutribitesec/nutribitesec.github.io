# Paneles de Nutribites (dueño y vendedor)

| Panel | Dirección | Para quién |
|---|---|---|
| Dueño / administración | `/admin/` | Ver en vivo ruta, visitas, ventas y equipo; asignar rutas de hasta 30 puntos, revisar las tiendas propuestas; gestionar clientes y productos |
| Colaboradores externos | `/subir/` | Link público (sin clave) para subir la foto de la fachada, la ubicación y la calificación de una tienda. Quedan **pendientes** hasta que el dueño las apruebe |
| Vendedor | `/vendedor/` | Celular: ver su ruta del día en el mapa, marcar llegada con GPS, tomar pedido o registrar por qué no compró |

Todo es HTML/JS estático (funciona en GitHub Pages). Mapa: OpenStreetMap + Leaflet.

## Modo demo (el que viene por defecto)
Con `assets/config.js` vacío, los paneles funcionan con datos de ejemplo guardados en el navegador. Sirve para ver y aprobar el diseño. **No comparte datos entre dispositivos.**

## Pasar a producción con Supabase
Las tablas viven en un schema propio (`nutribites`), así que el mismo proyecto de Supabase puede alojar otros proyectos sin mezclarse.
1. Crea o elige tu proyecto en https://supabase.com.
2. **SQL Editor** → pega todo `supabase/schema.sql` → Run.
3. **Settings → API → Exposed schemas**: agrega `nutribites` y guarda.
4. **Authentication → Users → Add user** (marca *Auto Confirm*): uno para el dueño y uno por vendedor.
5. En el SQL Editor crea sus perfiles con `select nutribites.crear_perfil('correo','Nombre','admin'|'vendedor','telefono');` (ejemplos al final de `schema.sql`).
6. **Settings → API**: copia *Project URL* y la clave *anon public* en `assets/config.js`.
7. Sube los cambios a `main`.

Notas con varios proyectos en el mismo Supabase:
- El login (`auth.users`) es compartido, pero solo entra a Nutribites quien tenga perfil en `nutribites.profiles`; las reglas RLS lo exigen.
- El plan gratuito pausa el proyecto tras una semana sin actividad. Para un sistema de uso diario conviene el plan Pro.

## Uso diario
1. El dueño abre **Asignar rutas**, elige vendedor, mueve el mapa a la zona y pulsa *Sugerir cercanos* (o toca puntos a mano), *Optimizar orden* y *Asignar ruta*.
2. El vendedor abre `/vendedor/` en su celular (puede añadirlo a la pantalla de inicio) y sigue la ruta parada por parada.
3. El dueño ve en **Resumen en vivo** cada llegada, pedido y no-compra al instante, y la posición del vendedor.

## Red de tiendas propuestas (`/subir/`)
1. Comparte el link `…/subir/` con los vendedores de otras empresas (se copia desde **Tiendas propuestas** en el panel del dueño).
2. Cada envío pide solo: foto de la fachada, ubicación (GPS o punto en el mapa) y dos preguntas: ¿vende frutos secos? y ¿vende snacks para mascotas? No pide nombre ni datos de la empresa; el formulario es neutro (sin marca).
3. Los envíos llegan a **Tiendas propuestas** como pendientes, con aviso de posible duplicado si ya hay un cliente a menos de 60 m. Al **aprobar**, la tienda pasa a Clientes (puedes ponerle nombre o dejarla sin nombre); al rechazar queda registrado el motivo.
4. En **Asignar rutas**, "Sugerir cercanos" puede limitarse a las tiendas que venden frutos secos o snacks de mascotas, para armar rutas de 30 puntos con tiendas efectivas.

Mapa: Leaflet con datos de OpenStreetMap, sin claves. El formulario público usa el mapa estándar de OpenStreetMap (claro, fácil de leer al aire libre); los paneles usan el mismo mapa con un filtro oscuro.

Protecciones del link abierto: solo permite insertar (nunca leer), todo queda pendiente, la foto es un JPG de hasta 3 MB, hay un campo trampa para robots y la base limita a 20 envíos por minuto y 300 por hora. Un link abierto no se puede blindar del todo: si ves abuso, el siguiente paso es un código por colaborador.
Las fotos huérfanas (subidas sin enviar el formulario) conviene borrarlas de vez en cuando en Storage → `nb-fachadas`.

## Instalar como app (pantalla de inicio)
Son instalables el **panel del dueño** (`/admin/`, ícono azul) y la **app del vendedor** (`/vendedor/`, ícono verde). El formulario público `/subir/` no.
- **Android (Chrome):** menú ⋮ → *Instalar app*, o el botón **Instalar app** (panel) / **⬇ Instalar** (vendedor).
- **iPhone / iPad (Safari):** *Compartir* → *Agregar a inicio*.
- **Computador:** el ícono de instalar al final de la barra de direcciones.

Los íconos son el logo oficial sobre un fondo colorido (rayos y confeti). Se generan con `python3 tools/generar-iconos.py` (requiere Pillow); si cambias el logo, vuelve a correrlo. Los archivos llevan un sufijo de versión (`-v3`): al cambiar el diseño sube `VERSION` en el script y corre `git mv`/reemplaza las referencias, para que los teléfonos descarguen los íconos nuevos en lugar de la copia guardada. Las apps abren sin internet con la última copia, pero los datos siempre se piden en línea. Quien ya instaló el ícono anterior debe quitarlo y volver a agregarlo para ver el nuevo.
