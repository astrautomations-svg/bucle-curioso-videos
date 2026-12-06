# Guiones del 24 de diciembre de 2026 al 30 de enero de 2027 · @astra.automations
# 33 reels (lunes a sábado; el domingo va carrusel): 11 de la tanda nueva (7 cierran diciembre) + 22 nuevos.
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
'REVISADO': ('REVISADO', 'Un mensaje urgente no se puede quedar en «leído»', 'Clínica de fisio', 'Madera', 'REVISADO', '', [
('0–3 s', '«Un paciente escribe algo urgente. Alguien lo lee… y se queda ahí. Eso aquí no pasa.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Cuando el asistente detecta una urgencia, avisa al equipo en el panel. Y el aviso no desaparece por leerlo.»', 'Aviso rojo «URGENTE» fijo en el panel (datos de ejemplo).'),
('12–22 s', '(voz en off) «Solo se quita cuando una persona pulsa «Marcar revisado». Así siempre se sabe quién se ha hecho cargo.»', 'Clic en «Marcar revisado» → aviso verde con nombre y hora.'),
('22–30 s', '«Leer no es atender. Comenta REVISADO.»', 'Tú a cámara. Pastilla «Comenta REVISADO».')]),
'SINCERO': ('SINCERO', 'Nuestros asistentes dicen que son una IA. A propósito.', 'Todos', 'Terraza', 'SINCERO', 'COMPROBAR ANTES DE GRABAR el dato legal: obligación de transparencia del Reglamento europeo de IA (art. 50). Si no cuadra, quita la frase de la ley.', [
('0–3 s', '«Nuestros asistentes dicen que son una inteligencia artificial. Y lo hacemos a propósito.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Podríamos hacer que pareciera una persona. Pero en cuanto el cliente lo descubre, pierdes algo que cuesta mucho recuperar: su confianza.»', 'Chat: «¿Eres una persona?» → «Soy el asistente virtual de…».'),
('12–22 s', '(voz en off) «Además, la normativa europea ya obliga a avisar de que hablas con una IA. Y lo que importa es que te resuelva, no quién te resuelve.»', 'Rótulo «TRANSPARENCIA».'),
('22–30 s', '«Un asistente honesto vende más que uno que finge. Comenta SINCERO.»', 'Tú a cámara. Pastilla «Comenta SINCERO».')]),
'EMPIEZA': ('EMPIEZA', 'No empieces por el chatbot de tu web', 'Todos', 'Madera', 'EMPIEZA', 'Es opinión tuya: dilo como consejo, sin cifras.', [
('0–3 s', '«Si vas a meter IA en tu negocio, no empieces por el chatbot de tu web.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Tus clientes no te escriben en la web. Te escriben por WhatsApp, te llaman o te mandan un correo. Ahí es donde se te escapan.»', 'Iconos: web apagada; WhatsApp, teléfono y correo encendidos.'),
('12–22 s', '(voz en off) «Empieza por el canal por el que más te escriben. Cuando eso funcione, lo demás viene solo.»', 'Flecha que va de WhatsApp al resto.'),
('22–30 s', '«Primero donde están tus clientes, luego donde quieres que estén. Comenta EMPIEZA.»', 'Tú a cámara. Pastilla «Comenta EMPIEZA».')]),
'PRECIO': ('PRECIO', '¿Cuánto cuesta un sistema así? Depende de tres cosas', 'Todos', 'Terraza', 'PRECIO', 'Sin precios concretos: solo de qué depende.', [
('0–3 s', '«La pregunta que más me hacen: ¿cuánto cuesta esto? Depende de tres cosas.»', 'Tú a cámara. Rótulo «¿CUÁNTO CUESTA?».'),
('3–10 s', '(voz en off) «Una: por cuántos sitios te escriben tus clientes. No es lo mismo solo WhatsApp que WhatsApp, llamadas y correo.»', 'Rótulo «1 · CANALES».'),
('10–17 s', '(voz en off) «Dos: con qué tiene que conectarse. Tu agenda, tu programa de facturas, tu tienda online.»', 'Rótulo «2 · CONEXIONES».'),
('17–24 s', '(voz en off) «Tres: cuánto tiene que hacer solo y cuánto tiene que avisar a una persona.»', 'Rótulo «3 · AUTONOMÍA».'),
('24–31 s', '«Si alguien te da un precio sin preguntarte esto, desconfía. Comenta PRECIO.»', 'Tú a cámara. Pastilla «Comenta PRECIO».')]),
'DERIVA': ('DERIVA', 'Cada paciente, con la psicóloga que le toca', 'Psicología', 'Madera', 'DERIVA', 'Sin nombre de la consulta ni datos de pacientes.', [
('0–3 s', '«En una consulta con varias psicólogas, ¿quién decide con quién va cada paciente nuevo?»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «El asistente recoge lo básico: qué le pasa, si es online o presencial, qué horario le viene. Sin pedir detalles íntimos por chat.»', 'Chat con preguntas suaves (datos de ejemplo).'),
('12–22 s', '(voz en off) «Con eso, el equipo deriva al paciente a la profesional que mejor encaja, y la cita sale en su agenda.»', 'Tarjeta del paciente → agenda de una psicóloga.'),
('22–30 s', '«Empezar con la persona adecuada ya es parte de la terapia. Comenta DERIVA.»', 'Tú a cámara. Pastilla «Comenta DERIVA».')]),
'EXPEDIENTE': ('EXPEDIENTE', 'Todo tu expediente, en un solo enlace', 'Despacho', 'Terraza', 'EXPEDIENTE', 'Confirmar antes de grabar cómo funcionan los enlaces de descarga del despacho. Sin datos reales.', [
('0–3 s', '«"¿Me podéis mandar todos los documentos de mi caso?" Antes era una tarde entera.»', 'Tú a cámara.'),
('3–12 s', '(voz en off) «Buscar cada archivo, adjuntarlos uno a uno, que el correo pese demasiado…»', 'Carpetas desordenadas y un correo rebotado.'),
('12–22 s', '(voz en off) «Ahora el cliente recibe un enlace privado y se descarga todo su expediente de una vez.»', 'Enlace → archivo comprimido con documentos de ejemplo.'),
('22–30 s', '«El cliente no debería tener que perseguir sus papeles. Comenta EXPEDIENTE.»', 'Tú a cámara. Pastilla «Comenta EXPEDIENTE».')]),
'SENALES': ('SENALES', 'Tres señales de que tu negocio ya necesita automatizar', 'Todos', 'Madera', 'SEÑALES', '', [
('0–3 s', '«Tres señales de que tu negocio ya necesita automatizar. Si tienes dos, es ya.»', 'Tú a cámara. Rótulo «3 SEÑALES».'),
('3–10 s', '(voz en off) «Una: contestas mensajes por la noche o en tu día libre.»', 'Rótulo «1 · CONTESTAS FUERA DE HORA».'),
('10–17 s', '(voz en off) «Dos: alguien de tu equipo pasa horas copiando datos de un sitio a otro.»', 'Rótulo «2 · COPIAR Y PEGAR».'),
('17–24 s', '(voz en off) «Tres: te enteras tarde de que un cliente se ha ido.»', 'Rótulo «3 · TE ENTERAS TARDE».'),
('24–31 s', '«¿Cuántas tienes? Comenta SEÑALES y te digo por cuál empezaría.»', 'Tú a cámara. Pastilla «Comenta SEÑALES».')]),
}

# Calendario (lunes a sábado): sin dos seguidos del mismo sector y alternando técnico / informativo.
CAL = [
('jue 24 dic', '12'), ('vie 25 dic', '09'), ('sáb 26 dic', '02'), ('lun 28 dic', '03'), ('mar 29 dic', '05'), ('mié 30 dic', '08'), ('jue 31 dic', '13'),
('vie 1 ene', 'DNI'), ('sáb 2 ene', '01'), ('lun 4 ene', 'DOS'), ('mar 5 ene', 'N03'), ('mié 6 ene', 'SINCERO'), ('jue 7 ene', 'N04'),
('vie 8 ene', 'CORREO'), ('sáb 9 ene', 'REVISADO'), ('lun 11 ene', 'PUBLICAR'), ('mar 12 ene', 'N06'), ('mié 13 ene', 'EXPEDIENTE'), ('jue 14 ene', 'PERMISOS'),
('vie 15 ene', 'EMPIEZA'), ('sáb 16 ene', 'N11'), ('lun 18 ene', 'VUELVE'), ('mar 19 ene', '07'), ('mié 20 ene', 'HOJA'), ('jue 21 ene', 'SENALES'),
('vie 22 ene', 'NOTA'), ('sáb 23 ene', 'SINIA'), ('lun 25 ene', '11'), ('mar 26 ene', 'UNA'), ('mié 27 ene', 'DERIVA'), ('jue 28 ene', '10'),
('vie 29 ene', 'PAPEL'), ('sáb 30 ene', 'PRECIO'),
]
R = []
for i, (dia, k) in enumerate(CAL, 1):
    r = N.get(k) or T[k]
    R.append((f'{i:02d}', r[1], r[2], r[3], r[4], r[5], r[6], dia))
assert len({r[4] for r in R}) == len(R), 'CTA repetido'
