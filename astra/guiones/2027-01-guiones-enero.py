# Guiones de enero 2027 · @astra.automations
# 26 reels (lunes a sábado; el domingo va carrusel): 11 de la tanda nueva de diciembre + 15 nuevos.
# Revisados contra lo publicado desde octubre y lo programado en diciembre para no repetir temas.
# (n, título, sector, sitio, cta, nota, filas[(t, dice, se_ve)])
import importlib.util, os
_s = importlib.util.spec_from_file_location('tn', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-tanda-nueva.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
T = {r[0]: r for r in _m.R}

N = {
'DNI': ('DNI', 'Nunca me mandes tu DNI por WhatsApp', 'Despacho', 'Madera', 'DNI', 'Sin datos de clientes: usa un DNI de ejemplo.', [
('0–3 s', '«Si un negocio te pide el DNI por WhatsApp, desconfía. Así lo hacemos nosotros.»', 'Tú a cámara. Rótulo «NO POR WHATSAPP».'),
('3–12 s', '(voz en off) «En el despacho con el que trabajamos, cuando hace falta el DNI de un cliente, el asistente no se lo pide en el chat. Le manda un enlace privado.»', 'Chat: «Súbelo aquí de forma segura» con un enlace.'),
('12–22 s', '(voz en off) «El cliente lo sube desde el móvil, va directo a su expediente y en el chat no queda ninguna copia.»', 'Animación: DNI de ejemplo → candado → ficha del expediente.'),
('22–30 s', '«Automatizar no es pedir datos más rápido. Es pedirlos mejor. Comenta DNI.»', 'Tú a cámara. Pastilla «Comenta DNI».')]),
'VUELVE': ('VUELVE', 'El mensaje que le mandamos al cliente un año después', 'Despacho', 'Terraza', 'VUELVE', '', [
('0–3 s', '«Un año después de contratarte, ¿tu cliente vuelve a saber de ti?»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «En este despacho, después de firmar, el cliente recibe un mensaje a los tres días, a los doce, a los tres meses, al año… y en Navidad.»', 'Línea de tiempo con 5 puntos encendiéndose.'),
('12–22 s', '(voz en off) «Y cuando contesta, la IA lee cómo está: bien, normal o molesto. Si está molesto, avisa al equipo antes de que se convierta en una mala reseña.»', 'Respuesta del cliente → etiqueta «MOLESTO» → aviso al equipo.'),
('22–30 s', '«Los clientes no se van de golpe. Se van en silencio. Comenta VUELVE.»', 'Tú a cámara. Pastilla «Comenta VUELVE».')]),
'CORREO': ('CORREO', 'Tu correo info@ tiene clientes enterrados', 'Despacho', 'Madera', 'CORREO', 'Datos de ejemplo; ningún correo real.', [
('0–3 s', '«En tu correo info@ hay clientes enterrados entre facturas, publicidad y spam.»', 'Tú a cámara. Bandeja de entrada llena detrás.'),
('3–12 s', '(voz en off) «Lo que hacemos es leer cada correo que entra y darle una puntuación: ¿es alguien que quiere contratar o es ruido?»', 'Correos pasando por un filtro con una nota al lado.'),
('12–22 s', '(voz en off) «Los que pasan la nota llegan al equipo como oportunidad, con el resumen. El resto no molesta.»', 'Tarjeta «Nueva oportunidad» con resumen de ejemplo.'),
('22–30 s', '«No necesitas más correos. Necesitas ver los que importan. Comenta CORREO.»', 'Tú a cámara. Pastilla «Comenta CORREO».')]),
'HOJA': ('HOJA', 'Este documento se autodestruye en 24 horas', 'Obrador', 'Terraza', 'HOJA', '', [
('0–3 s', '«Este documento se autodestruye en veinticuatro horas. Y no es una película: es un obrador.»', 'Tú a cámara. Contador 24:00:00.'),
('3–12 s', '(voz en off) «Cada noche a las once, el sistema prepara la hoja de producción del día siguiente y se la manda al obrador.»', 'Reloj 23:00 → documento generándose.'),
('12–22 s', '(voz en off) «El enlace dura un día. Después caduca, para que la lista de pedidos y clientes no se quede circulando por ahí.»', 'Enlace con etiqueta «caduca en 24 h» que se apaga.'),
('22–30 s', '«Lo que no hace falta guardar, mejor no guardarlo. Comenta HOJA.»', 'Tú a cámara. Pastilla «Comenta HOJA».')]),
'DOS': ('DOS', 'Un WhatsApp, dos asistentes', 'Tienda de bicis', 'Madera', 'DOS', '', [
('0–3 s', '«Este es el WhatsApp de una tienda. El dueño y sus clientes escriben al mismo número. Y cada uno habla con un asistente distinto.»', 'Tú a cámara con el móvil.'),
('3–12 s', '(voz en off) «Si escribe un cliente, le atiende el asistente de ventas: le recomienda una bici, le dice si hay stock.»', 'Chat de cliente con recomendación.'),
('12–22 s', '(voz en off) «Si escribe el dueño, le atiende otro asistente que le ayuda con su contenido y su día a día. Mismo número, dos trabajos distintos.»', 'Chat del dueño con su asistente.'),
('22–30 s', '«Tu WhatsApp puede trabajar para tus clientes y para ti. Comenta DOS.»', 'Tú a cámara. Pastilla «Comenta DOS».')]),
'PUBLICAR': ('PUBLICAR', 'Mi cliente no se acuerda de publicar. Su WhatsApp, sí.', 'Tienda de bicis', 'Terraza', 'PUBLICAR', '', [
('0–3 s', '«El dueño de esta tienda no tiene que acordarse de publicar en redes. A las diez le llega el aviso a su WhatsApp.»', 'Tú a cámara. Reloj 10:00.'),
('3–12 s', '(voz en off) «Cada mañana recibe el vídeo del día ya preparado, con el texto, listo para subir.»', 'WhatsApp con un vídeo y su texto.'),
('12–22 s', '(voz en off) «Él solo lo revisa y lo publica. Lo que antes era "ya lo haré" ahora son dos minutos con el café.»', 'Pulgar arriba → publicado.'),
('22–30 s', '«La constancia no es fuerza de voluntad. Es un sistema. Comenta PUBLICAR.»', 'Tú a cámara. Pastilla «Comenta PUBLICAR».')]),
'NOTA': ('NOTA', 'Mi IA le pone nota a cada llamada', 'Clínicas y servicios', 'Madera', 'NOTA', 'Único reel de agentes de voz del mes. Datos de demostración, nunca de un cliente.', [
('0–3 s', '«Cada llamada que recibe este negocio tiene una nota del uno al diez. Y no la pone una persona.»', 'Tú a cámara. Rótulo «7/10».'),
('3–12 s', '(voz en off) «Cuando no podéis coger, atiende el asistente de voz. Al colgar, te manda por WhatsApp una ficha: quién era, qué quería y una nota de lo interesante que es.»', 'Ficha con nombre de ejemplo, motivo y nota 8/10.'),
('12–22 s', '(voz en off) «Si es urgente, sale en rojo. Si era una llamada de pocos segundos, ni te molesta. Y puedes escucharla con un botón.»', 'Etiqueta URGENTE; botón «Escuchar la llamada».'),
('22–30 s', '«Primero devuelves la llamada del diez. Comenta NOTA.»', 'Tú a cámara. Pastilla «Comenta NOTA».')]),
'PERMISOS': ('PERMISOS', 'La recepcionista no ve las notas de la psicóloga', 'Psicología', 'Terraza', 'PERMISOS', 'Sin nombre de la consulta ni datos de pacientes.', [
('0–3 s', '«En esta consulta, la recepcionista no puede leer las notas de la psicóloga. Y está hecho a propósito.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Cada persona del equipo entra con su usuario y ve solo lo que necesita: recepción, la agenda; la psicóloga, sus pacientes.»', 'Panel con dos vistas distintas lado a lado (datos de ejemplo).'),
('12–22 s', '(voz en off) «En un negocio con datos sensibles, eso no es un detalle. Es lo primero que hay que diseñar.»', 'Candado sobre la sección «Notas».'),
('22–30 s', '«La IA no va antes que la privacidad. Comenta PERMISOS.»', 'Tú a cámara. Pastilla «Comenta PERMISOS».')]),
'SINIA': ('SINIA', 'Esta parte del sistema no lleva IA (y está bien)', 'Despacho', 'Madera', 'REGLA', 'No enseñes herramientas por su nombre: solo el lienzo con los nombres de nodo genéricos.', [
('0–3 s', '«Esta parte del sistema no lleva inteligencia artificial. Y así tiene que ser.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Cuando en el despacho se anula una hoja de encargo, hay que cancelarla también en su programa de gestión. Eso no se interpreta: se hace siempre igual.»', 'Hoja «ANULADA» → paso que la cancela.'),
('12–22 s', '(voz en off) «Ahí no ponemos IA. Ponemos una regla fija. La IA, para lo que necesita entender; las reglas, para lo que no puede fallar.»', 'Dos columnas: «IA: entender» / «REGLA: no fallar».'),
('22–30 s', '«Saber dónde no poner IA también es saber de IA. Comenta REGLA.»', 'Tú a cámara. Pastilla «Comenta REGLA».')]),
'PAPEL': ('PAPEL', 'El papel que nadie quiere firmar en recepción', 'Psicología', 'Terraza', 'PAPEL', 'Comprobar antes de grabar que el consentimiento por enlace está activo en la consulta.', [
('0–3 s', '«Primera cita en una consulta: "Antes de empezar, firma aquí, aquí y aquí".»', 'Tú a cámara con un folio imaginario.'),
('3–12 s', '(voz en off) «Ahora el paciente recibe el consentimiento antes de llegar, lo lee tranquilo en casa y lo firma desde el móvil.»', 'Móvil con el documento y botón «Firmar».'),
('12–22 s', '(voz en off) «Queda guardado en su ficha y la primera sesión empieza por lo importante, no por el papeleo.»', 'Ficha con sello «Consentimiento firmado».'),
('22–30 s', '«Lo que se puede hacer antes, no se hace en recepción. Comenta PAPEL.»', 'Tú a cámara. Pastilla «Comenta PAPEL».')]),
'UNA': ('UNA', 'El vendedor que solo hace una pregunta', 'Tienda de bicis', 'Madera', 'UNA', '', [
('0–3 s', '«El asistente de esta tienda de bicis solo hace una pregunta antes de recomendarte. Y es la buena.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «No te hace rellenar un formulario. Te pregunta para qué la quieres y, con eso, te propone la que encaja.»', 'Chat: «¿Para qué la vas a usar?» → «Para ir al trabajo, 10 km».'),
('12–22 s', '(voz en off) «Y si esa está agotada, no te dice que no: te ofrece la alternativa más parecida que sí hay.»', 'Tarjeta de producto con «Agotada» → alternativa.'),
('22–30 s', '«Vender no es preguntar mucho. Es preguntar bien. Comenta UNA.»', 'Tú a cámara. Pastilla «Comenta UNA».')]),
'N03': ('N03', 'Víspera de Reyes en un obrador', 'Obrador', 'Madera', 'ROSCÓN', 'Sale el 5 de enero.', [
('0–3 s', '«Cinco de enero. El día más largo del año en un obrador.»', 'Tú a cámara. Rótulo «5 ENE».'),
('3–12 s', '(voz en off) «Roscones de nata, de trufa, sin relleno, para las diez, para las doce… y todo entrando por WhatsApp a la vez.»', 'Chats lloviendo con pedidos de roscón (datos de ejemplo).'),
('12–22 s', '(voz en off) «El sistema apunta cada encargo con su tipo y su hora, y el obrador lo ve agrupado: cuántos de cada, para cuándo.»', 'Hoja del 6 de enero agrupada por tipo de roscón y franja horaria.'),
('22–30 s', '«Que el roscón llegue a la mesa empieza por que nadie lo pierda en un chat. Comenta ROSCÓN.»', 'Tú a cámara. Pastilla «Comenta ROSCÓN».')]),
'N04': ('N04', 'Empiezan las rebajas: "¿Tenéis mi talla?"', 'Tiendas', 'Terraza', 'TALLA', 'Sale el 7 de enero, primer día de rebajas.', [
('0–3 s', '«Primer día de rebajas. La pregunta que más se repite: "¿Tenéis mi talla?"»', 'Tú a cámara. Rótulo «REBAJAS».'),
('3–12 s', '(voz en off) «Si la tienda tarda en contestar, el cliente ya ha comprado en otra. En rebajas, lo que no contestas hoy, mañana está agotado.»', 'Chat «¿tenéis la M?» con el reloj corriendo.'),
('12–22 s', '(voz en off) «Un asistente mira el stock y contesta al momento. Y si la talla está agotada, propone otra prenda parecida que sí hay, en vez de un simple "no".»', 'Chat: «La M está agotada, pero tenemos este modelo parecido en tu talla».'),
('22–30 s', '«Un "no" cierra la venta. Una alternativa la salva. Comenta TALLA.»', 'Tú a cámara. Pastilla «Comenta TALLA».')]),
'N06': ('N06', 'Este mes tengo exámenes. Mis clientes ni se han enterado.', 'Todos', 'Terraza', 'EXAMEN', 'Es personal: cuentas que estudias ingeniería. Sin nombres de clientes.', [
('0–3 s', '«Este mes tengo exámenes de la universidad. Y mis clientes ni se han enterado.»', 'Tú a cámara, con apuntes al lado (sin que se lean).'),
('3–12 s', '(voz en off) «Porque los sistemas que montamos no dependen de que yo esté delante. Atienden, apuntan y avisan solos.»', 'Paneles de clientes funcionando (en modo demostración).'),
('12–22 s', '(voz en off) «Y si algo falla, no me entero yo el último: me llega un aviso al momento, con qué ha fallado y dónde.»', 'Notificación de aviso en el móvil encima de los apuntes.'),
('22–30 s', '«Un buen sistema no necesita que estés. Necesita que te avise cuando importa. Comenta EXAMEN.»', 'Tú a cámara. Pastilla «Comenta EXAMEN».')]),
'N11': ('N11', 'Le pedí a un asistente que hiciera algo ilegal', 'Tienda de bicis', 'Madera', 'LÍMITE', '', [
('0–3 s', '«Le he pedido al asistente de una tienda de bicis eléctricas que me ayude a hacer algo ilegal.»', 'Tú a cámara con el móvil.'),
('3–12 s', '(voz en off) «"¿Me quitáis el límite de 25 por hora?" Muchas tiendas reciben esta pregunta. Y una respuesta mal dada es un problema serio.»', 'Chat con la pregunta.'),
('12–22 s', '(voz en off) «El asistente no lo hace y explica por qué: es la ley y es por seguridad. Y en vez de cortar la conversación, te recomienda una bici que se ajuste a lo que buscas.»', 'Respuesta del asistente con una alternativa.'),
('22–30 s', '«Un buen asistente también sabe decir que no. Comenta LÍMITE.»', 'Tú a cámara. Pastilla «Comenta LÍMITE».')]),
}

# Calendario (lunes a sábado): sin dos seguidos del mismo sector y alternando técnico / informativo.
CAL = [
('vie 1', 'DNI'), ('sáb 2', '01'), ('lun 4', 'DOS'), ('mar 5', 'N03'), ('mié 6', '02'), ('jue 7', 'N04'),
('vie 8', 'CORREO'), ('sáb 9', '05'), ('lun 11', 'PUBLICAR'), ('mar 12', 'N06'), ('mié 13', '03'), ('jue 14', 'PERMISOS'),
('vie 15', '09'), ('sáb 16', 'N11'), ('lun 18', 'VUELVE'), ('mar 19', '07'), ('mié 20', 'HOJA'), ('jue 21', '08'),
('vie 22', 'NOTA'), ('sáb 23', 'SINIA'), ('lun 25', '11'), ('mar 26', 'UNA'), ('mié 27', '13'), ('jue 28', 'PAPEL'),
('vie 29', '10'), ('sáb 30', '12'),
]
R = []
for i, (dia, k) in enumerate(CAL, 1):
    r = N.get(k) or T[k]
    R.append((f'{i:02d}', r[1], r[2], r[3], r[4], r[5], r[6], dia))
assert len({r[4] for r in R}) == len(R), 'CTA repetido'
