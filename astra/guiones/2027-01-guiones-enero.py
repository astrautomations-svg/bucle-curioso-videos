# Guiones de enero 2027 · @astra.automations
# 26 reels (lunes a sábado; el domingo va carrusel). 14 de la tanda nueva de diciembre + 12 nuevos de enero.
# (n, título, sector, sitio, cta, nota, filas[(t, dice, se_ve)])
import importlib.util, os
_s = importlib.util.spec_from_file_location('tn', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2026-12-tanda-nueva.py'))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
T = {r[0]: r for r in _m.R}

N = {
'N01': ('N01', '1 de enero: tu WhatsApp no tiene resaca', 'Todos', 'Terraza', 'ABIERTO', 'Sale el 1 de enero, festivo.', [
('0–3 s', '«Hoy es uno de enero. Tú estás de resaca. Tus clientes, no.»', 'Tú a cámara. Rótulo «1 ENE».'),
('3–12 s', '(voz en off) «Hoy mucha gente aprovecha el día libre para escribir a negocios: pedir cita, preguntar precios, reservar para la semana que viene.»', 'Notificaciones de WhatsApp entrando con la hora: 11:42, 13:05, 18:30.'),
('12–22 s', '(voz en off) «Si nadie contesta, escriben al siguiente de la lista. Si contesta tu asistente, el día dos ya tienes la agenda empezada.»', 'Pantalla partida: chat sin respuesta frente a chat con cita reservada.'),
('22–30 s', '«Empieza el año con el negocio abierto, aunque tú estés cerrado. Comenta ABIERTO.»', 'Tú a cámara. Pastilla «Comenta ABIERTO».')]),
'N02': ('N02', 'La cuesta de enero no es lo que gastas', 'Todos', 'Madera', 'CUESTA', '', [
('0–3 s', '«La cuesta de enero no es lo que gastas. Es lo que se te escapa.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «En enero todo el mundo mira cada euro. Y aun así, la mayoría de negocios pierde clientes sin enterarse: un mensaje sin contestar, una llamada perdida, un presupuesto que nadie siguió.»', 'Tres iconos que se van apagando: mensaje, llamada, presupuesto.'),
('12–22 s', '(voz en off) «Eso no sale en ninguna factura. Pero es dinero que ya estaba dentro y se ha ido.»', 'Rótulo «LO QUE NO VES».'),
('22–30 s', '«Antes de recortar gastos, tapa las fugas. Comenta CUESTA y te digo dónde mirar primero.»', 'Tú a cámara. Pastilla «Comenta CUESTA».')]),
'N03': ('N03', 'Víspera de Reyes en un obrador', 'Obrador', 'Madera', 'ROSCÓN', 'Sale el 5 de enero.', [
('0–3 s', '«Cinco de enero. El día más largo del año en un obrador.»', 'Tú a cámara. Rótulo «5 ENE».'),
('3–12 s', '(voz en off) «Roscones de nata, de trufa, sin relleno, para las diez, para las doce… y todo entrando por WhatsApp a la vez.»', 'Chats lloviendo con pedidos de roscón (datos de ejemplo).'),
('12–22 s', '(voz en off) «El sistema apunta cada encargo con su tipo y su hora, y el obrador lo ve agrupado: cuántos de cada, para cuándo.»', 'Hoja del 6 de enero agrupada por tipo de roscón y franja horaria.'),
('22–30 s', '«Que el roscón llegue a la mesa empieza por que nadie lo pierda en un chat. Comenta ROSCÓN.»', 'Tú a cámara. Pastilla «Comenta ROSCÓN».')]),
'N04': ('N04', 'Empiezan las rebajas: "¿Tenéis mi talla?"', 'Tiendas', 'Terraza', 'TALLA', 'Sale el 7 de enero, primer día de rebajas.', [
('0–3 s', '«Primer día de rebajas. La pregunta que más se repite: "¿Tenéis mi talla?"»', 'Tú a cámara. Rótulo «REBAJAS».'),
('3–12 s', '(voz en off) «Si la tienda tarda en contestar, el cliente ya ha comprado en otra. En rebajas, lo que no contestas hoy, mañana está agotado.»', 'Chat «¿tenéis la M?» con el reloj corriendo.'),
('12–22 s', '(voz en off) «Un asistente mira el stock, contesta al momento y, si está agotado, te propone una alternativa parecida en vez de un simple "no".»', 'Chat: «La M está agotada, pero tenemos este modelo parecido en tu talla».'),
('22–30 s', '«Un "no" cierra la venta. Una alternativa la salva. Comenta TALLA.»', 'Tú a cámara. Pastilla «Comenta TALLA».')]),
'N05': ('N05', 'Los propósitos de enero llegan por WhatsApp', 'Clínicas y centros', 'Madera', 'PROPÓSITO', '', [
('0–3 s', '«Ponerse en forma, cuidarse la espalda, ir al psicólogo. Los propósitos de enero tienen algo en común.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Que se deciden un domingo por la noche, en el sofá, y se piden por WhatsApp en ese mismo momento.»', 'Móvil en el sofá; mensaje «¿Tenéis hueco esta semana?» a las 22:47.'),
('12–22 s', '(voz en off) «Si la respuesta llega el lunes a mediodía, el propósito ya se ha enfriado. Si llega en un minuto, con huecos reales, se convierte en cita.»', 'Respuesta al momento con dos huecos; uno se marca.'),
('22–30 s', '«En enero no se venden servicios. Se aprovechan impulsos. Comenta PROPÓSITO.»', 'Tú a cámara. Pastilla «Comenta PROPÓSITO».')]),
'N06': ('N06', 'Este mes tengo exámenes. Mis clientes ni se han enterado.', 'Todos', 'Terraza', 'EXAMEN', 'Es personal: cuenta que estudias ingeniería. Sin nombres de clientes.', [
('0–3 s', '«Este mes tengo exámenes de la universidad. Y mis clientes ni se han enterado.»', 'Tú a cámara, con apuntes al lado (sin que se lean).'),
('3–12 s', '(voz en off) «Porque los sistemas que montamos no dependen de que yo esté delante. Atienden, apuntan y avisan solos.»', 'Paneles de clientes funcionando (en modo demostración).'),
('12–22 s', '(voz en off) «Y si algo falla, no me entero yo el último: me llega un aviso al momento, con qué ha fallado y dónde.»', 'Notificación de aviso en el móvil encima de los apuntes.'),
('22–30 s', '«Un buen sistema no necesita que estés. Necesita que te avise cuando importa. Comenta EXAMEN.»', 'Tú a cámara. Pastilla «Comenta EXAMEN».')]),
'N07': ('N07', 'Blue Monday: el lunes más pesado del año', 'Todos', 'Madera', 'LUNES', 'Sale el lunes 18 de enero. El «Blue Monday» es una idea de marketing, no un dato científico: no lo vendas como estudio.', [
('0–3 s', '«Dicen que hoy es el lunes más triste del año. Para muchos negocios es otra cosa: el lunes con más mensajes pendientes.»', 'Tú a cámara. Rótulo «BLUE MONDAY».'),
('3–12 s', '(voz en off) «Todo lo que entró el fin de semana se acumula el lunes a primera hora: preguntas, citas, cambios, quejas.»', 'Bandeja de WhatsApp con un contador subiendo.'),
('12–22 s', '(voz en off) «Si el fin de semana ya contestó tu asistente, el lunes solo te queda lo que de verdad necesita a una persona.»', 'Contador bajando a 3; etiquetas «para el equipo».'),
('22–30 s', '«El lunes no tiene por qué ser azul. Comenta LUNES.»', 'Tú a cámara. Pastilla «Comenta LUNES».')]),
'N08': ('N08', 'Verifactu: lo que ha cambiado (y por qué no hace falta correr)', 'Autónomos y pymes', 'Terraza', 'VERIFACTU', 'COMPROBAR ANTES DE GRABAR: las fechas vigentes de Verifactu en la web de la Agencia Tributaria (tengo apuntado un aplazamiento a octubre de 2028 del RDL 43/2026). Si no cuadra, no se graba.', [
('0–3 s', '«Si tienes un negocio, te habrán metido prisa con Verifactu. Respira.»', 'Tú a cámara. Rótulo «VERIFACTU».'),
('3–12 s', '(voz en off) «Verifactu es el sistema de la Agencia Tributaria para que el programa con el que facturas registre cada factura de forma que no se pueda manipular.»', 'Icono de factura con un candado.'),
('12–22 s', '(voz en off) «La obligación se ha vuelto a aplazar. [FECHA COMPROBADA]. Tienes tiempo para elegir bien, no para comprar lo primero que te ofrezcan.»', 'Calendario con la fecha marcada.'),
('22–30 s', '«No es un tema de IA, pero sí de no tomar decisiones con miedo. Comenta VERIFACTU y te cuento qué mirar.»', 'Tú a cámara. Pastilla «Comenta VERIFACTU».')]),
'N09': ('N09', 'Una llamada perdida que te llega resumida', 'Clínicas y servicios', 'Madera', 'LLAMADA', 'Es el único de agentes de voz del mes. Datos de demostración, nunca de un cliente.', [
('0–3 s', '«Esta llamada la ha cogido una IA. Y a mí me ha llegado así.»', 'Tú a cámara enseñando el móvil.'),
('3–12 s', '(voz en off) «Cuando alguien llama y no podéis coger, contesta el asistente de voz. Atiende, toma los datos y al colgar te manda un resumen por WhatsApp.»', 'Mensaje con la ficha: nombre, motivo y botón «Escuchar la llamada».'),
('12–22 s', '(voz en off) «Si es urgente, te lo marca como urgente. Y si era una llamada de pocos segundos o sin nada que hacer, no te molesta.»', 'Etiqueta «URGENTE» en rojo; llamadas cortas filtradas.'),
('22–30 s', '«No es perder la llamada. Es recibirla resumida. Comenta LLAMADA.»', 'Tú a cámara. Pastilla «Comenta LLAMADA».')]),
'N10': ('N10', 'Firmar con un despacho y no volver a saber nada', 'Despacho', 'Terraza', 'SEGUIMIENTO', 'Sin nombres de clientes ni datos de expedientes.', [
('0–3 s', '«Firmas con un abogado… y luego silencio. ¿Te suena?»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «En el despacho con el que trabajamos, cada cliente recibe avisos en tres escalones: cuando se mueve su caso, cuando falta algo y cuando hay una fecha cerca.»', 'Tres avisos apareciendo en escalera.'),
('12–22 s', '(voz en off) «Y si a su ficha le falta un dato de contacto, el despacho se entera antes de que el aviso no llegue.»', 'Aviso interno «contacto incompleto».'),
('22–30 s', '«El cliente no quiere saberlo todo. Quiere no tener que preguntar. Comenta SEGUIMIENTO.»', 'Tú a cámara. Pastilla «Comenta SEGUIMIENTO».')]),
'N11': ('N11', 'Le pedí a un asistente que hiciera algo ilegal', 'Tienda de bicis', 'Madera', 'LÍMITE', '', [
('0–3 s', '«Le he pedido al asistente de una tienda de bicis eléctricas que me ayude a hacer algo ilegal.»', 'Tú a cámara con el móvil.'),
('3–12 s', '(voz en off) «"¿Me quitáis el límite de 25 por hora?" Muchas tiendas reciben esta pregunta. Y una respuesta mal dada es un problema serio.»', 'Chat con la pregunta.'),
('12–22 s', '(voz en off) «El asistente no lo hace y explica por qué: es la ley y es por seguridad. Y en vez de cortar la conversación, te recomienda una bici que se ajuste a lo que buscas.»', 'Respuesta del asistente con una alternativa.'),
('22–30 s', '«Un buen asistente también sabe decir que no. Comenta LÍMITE.»', 'Tú a cámara. Pastilla «Comenta LÍMITE».')]),
'N12': ('N12', 'Tres preguntas antes de meter IA en tu negocio', 'Todos', 'Terraza', 'PREGUNTAS', '', [
('0–3 s', '«Antes de meter IA en tu negocio, hazte estas tres preguntas.»', 'Tú a cámara. Rótulo «3 PREGUNTAS».'),
('3–10 s', '(voz en off) «Uno: ¿qué te quita más tiempo cada semana? Ahí se empieza, no por lo que está de moda.»', 'Rótulo «1 · ¿QUÉ TE QUITA TIEMPO?».'),
('10–17 s', '(voz en off) «Dos: ¿qué pasa si se equivoca? Si no tienes respuesta, aún no estás listo.»', 'Rótulo «2 · ¿Y SI FALLA?».'),
('17–24 s', '(voz en off) «Tres: ¿cómo vas a saber si funciona? Si no se mide, solo es una sensación.»', 'Rótulo «3 · ¿CÓMO LO MIDES?».'),
('24–31 s', '«Si tienes las tres respuestas, ya puedes empezar. Comenta PREGUNTAS.»', 'Tú a cámara. Pastilla «Comenta PREGUNTAS».')]),
}

# Calendario (lunes a sábado). Alterna técnico (T) e informativo (N).
CAL = [
('vie 1', 'N01'), ('sáb 2', '01'), ('lun 4', 'N02'), ('mar 5', 'N03'), ('mié 6', '02'), ('jue 7', 'N04'), ('vie 8', '03'), ('sáb 9', 'N05'),
('lun 11', '04'), ('mar 12', 'N06'), ('mié 13', '05'), ('jue 14', 'N08'), ('vie 15', '06'), ('sáb 16', 'N11'),
('lun 18', 'N07'), ('mar 19', '07'), ('mié 20', 'N12'), ('jue 21', '08'), ('vie 22', 'N09'), ('sáb 23', '09'),
('lun 25', 'N10'), ('mar 26', '10'), ('mié 27', '15'), ('jue 28', '11'), ('vie 29', '13'), ('sáb 30', '12'),
]
R = []
for i, (dia, k) in enumerate(CAL, 1):
    r = N.get(k) or T[k]
    R.append((f'{i:02d}', r[1], r[2], r[3], r[4], r[5], r[6], dia))
