# Historias diarias de @astra.automations

n8n («Instagram Astra · historias diarias», id IcjSqALD0WCckLJq) reparte cada día las historias de la entrada de `cola-historias.json` con la fecha de hoy y `estado: "aprobado"` entre las 9:30 y las 21:30 (Madrid), una a una; la última (CTA) sale por la tarde-noche (horarios por número de historias en el nodo «Historias de hoy»).

## Cómo se genera una secuencia
1. Añade la secuencia a `motor/secuencias_fuente.py` (lista `S`, formato v4: lee el docstring de `motor/historias.py` y copia el estilo de las secuencias que ya hay) y ejecútalo: escribe `secuencias.json`.
2. Para cada fecha nueva: `python3 motor/historias.py spec.json AAAA-MM-DD` (spec = `{"root": "<esta carpeta>", "seed": "AAAA-MM-DD", "frames": [...]}`).
3. Añade a `cola-historias.json`: `{"fecha", "hora": "09:30", "estado": "aprobado", "tema", "frames": ["astra/historias/AAAA-MM-DD/01.jpg", ...]}`.
4. Revisa las imágenes a ojo, haz commit y push a `main`.

## Estilo nuevo (aprobado el 20-11-2026): «cristal»
A partir de las historias posteriores al 21-11 se usa el estilo cristal de `estilo_cristal/maqueta.py`: contenedores translúcidos que desenfocan la foto de detrás (borde blanco fino, brillo arriba, sombra), desordenados y girados entre 1 y 3 grados, etiqueta de sección arriba («EL PROBLEMA», «LA SOLUCIÓN»…) y CTA con pastilla naranja «RESPONDE: «PALABRA»». Nada de emojis: los símbolos son los iconos 3D de `motor/res/iconos_glass/` (33, por carpetas). Fotos siempre desde el original a resolución completa, poco oscurecidas. Lo de las pastillas de colores y la caja azul de abajo era el estilo anterior. Motor: `motor/cristal.py` (secuencias en la lista `SC` de `secuencias_fuente.py`, bloques etiqueta/titular/wa/fila/cta; avisa si algo pisa la cara o se sale de la zona segura).

## Reglas (de Astra)
- Solo para dueños de negocio, con intención de venta: cada historia tiene que acercar a una venta, no lucirse ni «larpear» (nada de «mirad dónde estoy»). Las fotos de lugares o del día a día solo acompañan un mensaje de venta. Nada de enseñar herramientas de IA. Llamativo, sin ser cringe. Nunca inventar datos ni cifras.
- De 3 a 6 historias por día. No siempre el mismo número.
- La última siempre lleva el CTA (bloque `cta`).
- Estilo de las historias de Astra (v4): título condensado en caja azul arriba («EL PROBLEMA:», «EL COSTE REAL:», «LA SOLUCIÓN:»…), frases en pastillas de colores repartidas y algo torcidas, cada una con un icono o logo de app al lado, a veces una tarjeta de WhatsApp de ejemplo o un número grande con brillo. SIN hilos/líneas azules de neón (Astra no los quiere; no pongas "garabato"). Las flechas ➜➜ también las pone solo. Cierre: pregunta en naranja + «RESPONDE: "PALABRA"».
- Las frases de las pastillas, cortas (una línea mejor que dos). Nada por debajo de y≈1500 en historias que no sean la última (ahí van las flechas).
- En fotos donde sale la cara de Astra, pon "cara" en el frame (ver CARA en secuencias_fuente.py) y no pongas texto encima.
- Los chats son ejemplos genéricos (nombres de pila inventados, sin datos reales de clientes). Las cifras solo si son cuentas evidentes (1 h/día × 22 días = 22 h), nunca datos inventados.
- Nunca texto sobre la cara. Nada por encima de y=230 ni por debajo de y=1640 (salvo el CTA).
- La foto acompaña lo que dice esa historia.
- No juntes fotos parecidas en la misma secuencia. Grupos de parecidas en `banco/`:
  - escritorio de noche: 03, 20, 25, 46 (46: habitación a oscuras con la pantalla encendida y la ventana; buena para «trabajando a las tantas», «mientras tú descansas»)
  - él con el portátil: 02, 18, 27, 38, 39 (la 02 NO sirve en vertical: él sale en el borde y el recorte deja solo la mochila)
  - terraza: 04, 05, 07, 29
  - cenas y restaurante: 06, 08, 09, 10, 26, 30, 31, 52 (52: sala de restaurante casi vacía, mesas montadas y barra; buena para historias de reservas y hostelería: «mesas vacías que podían estar reservadas»)
  - coches: 11, 21, 22, 23, 24
  - costa: 16, 34, 35, 36, 37
  - paisajes y carretera: 12, 13, 14, 40
  - ciudad de noche: 15, 33
  - escenario y charla: 01, 19
  - sueltas: 17 (conduciendo), 28 (paseo con perros), 32 (gimnasio)
  - oficina y reunión: 41 (sala de reuniones, manos en el portátil; buena para «reunión con cliente», «implantación», «equipo»)
  - web de AstraTerapia: 43, 53 (53: el portátil con la web de AstraTerapia en una sala luminosa, de día; la web en el monitor de noche; buena para «así se ve el producto», «pruébalo». Sale pequeño el testimonio con el nombre de la clienta: no hacer zoom ni ponerlo en primer plano)
  - panel interno Astra HQ: 47, 48, 49 (47 en modo claro y 48 en modo oscuro: la captación; 49: la sección de anuncios con los reels. Nunca dos de ellas el mismo día. el panel de operaciones de Astra en el monitor, de noche; bueno para «así llevamos nuestro propio negocio», «medimos todo». Salen cifras de nuestra captación y del gasto en anuncios: no hacer zoom ni citarlas)
  - visita a la tele: 50, 51 (el mismo día, en las oficinas de una televisión: 50 José en la recepción con el logo de la cadena en la pared, 51 detrás de las cámaras en un plató. No tapar ni difuminar nada: que se vea el logo y el plató, eso da caché solo. Pero no decirlo en el texto ni presumir de ello: el texto va de vender, p. ej. «Hoy no he cogido el móvil en toda la mañana. Mi WhatsApp ha seguido contestando y dando citas». Usarlas poco)
  - laboratorio de la universidad: 44, 45 (osciloscopio y protoboard; buenas para «quién está detrás», «ingeniería», «cómo lo construimos»)
  - pausa y café: 42 (chocolate con churros; buena para «mientras tanto el sistema trabaja», «tu tiempo libre»)
- No repitas la misma foto dos días seguidos ni el mismo tema en la misma semana. Rota palabras del CTA (SISTEMA, VOLVER, LLAMADAS, CITAS, HORAS, NOCHE, RESEÑAS, TRATO…).

## Historias en vídeo
Una entrada con `"video": "astra/historias/AAAA-MM-DD/archivo.mp4"` (y `"frames": []`) publica ese vídeo como única historia del día, a la hora de `hora` (siempre a y media).

## Reserva
`reserva.json` guarda secuencias aprobadas que se quitaron de su día por si sirven otro. No se publican solas. El 25-12-2026 sale solo la felicitación en vídeo: no añadir nada más ese día.
