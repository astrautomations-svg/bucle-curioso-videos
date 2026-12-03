# (n, título, sector, sitio, cta, nota, filas[(t, dice, se_ve)])
R=[
('01','Tres tandas de recordatorios','Clínica de fisio','Madera','TANDAS','',[
('0–3 s','«"He perdido pacientes así." Me lo dijo la dueña de una clínica.»','Tú a cámara, plano medio.'),
('3–12 s','(voz en off) «Mandaba los recordatorios a todos a la vez. Y si el paciente no contestaba, nadie volvía a escribirle.»','Lista de citas con recordatorio «sin respuesta».'),
('12–24 s','(voz en off) «Ahora salen en tres tandas: a las diez, a las cuatro… y el domingo o festivo a las doce. Y nunca escribe antes de las nueve ni después de las nueve de la noche.»','Reloj animado con las 3 horas y la franja 9:00-21:00 marcada.'),
('24–32 s','«Un recordatorio no es mandar un mensaje. Es que el paciente venga. Comenta TANDAS y te enseño cómo quedaría en tu clínica.»','Tú a cámara. Pastilla «Comenta TANDAS».')]),
('02','"Vale." ¿Vale a qué?','Clínica de fisio','Terraza','VALE','',[
('0–3 s','«Un paciente contesta "vale". Solo eso. ¿A qué está diciendo que sí?»','Tú a cámara con cara de duda.'),
('3–14 s','(voz en off) «El sistema sabe a qué recordatorio contesta, de qué cita es y de qué paciente. Si es una confirmación clara, la marca. Si hay duda, no se la inventa.»','Chat: recordatorio → «vale» → cita marcada «confirmada».'),
('14–24 s','(voz en off) «Y si el paciente escribe "no puedo ir" o algo raro, avisa al equipo para que lo vea una persona.»','Notificación al equipo en el panel.'),
('24–32 s','«Lo fácil es contestar. Lo difícil es entender. Comenta VALE y te lo enseño por dentro.»','Tú a cámara. Pastilla «Comenta VALE».')]),
('03','Un Word, por dentro, es un zip','Despacho','Madera','ARCHIVO','',[
('0–3 s','«Un archivo de Word, por dentro, es un zip. Tu cliente no lo sabe. Mi sistema sí.»','Tú a cámara.'),
('3–14 s','(voz en off) «Hay documentos que una IA no consigue leer a la primera. Un Word raro, un Excel protegido… La mayoría de sistemas lo dejan ahí, sin leer.»','Icono de documento con aviso «no se ha podido leer».'),
('14–24 s','(voz en off) «El nuestro lo abre por dentro, lo vuelve a intentar a la media hora, hasta tres veces. Y si aun así no puede, se lo pasa al equipo. Nunca se pierde un papel.»','Animación: el Word se abre como carpeta; contador «1 · 2 · 3 intentos».'),
('24–32 s','«Comenta ARCHIVO si en tu despacho se pierde algún documento.»','Tú a cámara. Pastilla «Comenta ARCHIVO».')]),
('04','¿De dónde saca la IA lo que contesta?','Clínica de fisio','Terraza','FUENTE','',[
('0–3 s','«Le preguntas el precio al asistente de una clínica. ¿De dónde saca la respuesta? De internet, no.»','Tú a cámara.'),
('3–14 s','(voz en off) «Cada clínica tiene su base de conocimiento: precios, horarios, dirección, qué tratamientos hace. Lo escribe la propia clínica.»','Pantalla de la base de conocimiento (sin datos reales).'),
('14–24 s','(voz en off) «El asistente solo contesta con eso. Y si le preguntan algo que no está, no se lo inventa: lo pasa a una persona.»','Chat: pregunta fuera de la base → «Te paso con el equipo».'),
('24–32 s','«Comenta FUENTE y te enseño qué contestaría con la información de tu negocio.»','Tú a cámara. Pastilla «Comenta FUENTE».')]),
('05','El móvil de la clínica, de mano en mano','Clínica de fisio','Madera','MÓVIL','',[
('0–3 s','«Izquierda: el móvil de la clínica pasando de mano en mano. Derecha: el mismo WhatsApp, desde el ordenador de cada uno.»','Pantalla partida.'),
('3–14 s','(voz en off) «Antes, un solo móvil: quien lo tenía contestaba, y nadie sabía qué se había dicho.»','Izquierda: móvil en el mostrador con mensajes sin leer.'),
('14–24 s','(voz en off) «Ahora cada uno contesta desde su ordenador, con su firma, notas de voz incluidas. Y todo queda en la ficha del paciente.»','Derecha: panel con mensajes firmados por cada fisio.'),
('24–32 s','«Comenta MÓVIL si en tu negocio también hay "el móvil del trabajo".»','Tú a cámara. Pastilla «Comenta MÓVIL».')]),
('06','La foto del volante: antes y ahora','Clínica de fisio','Terraza','FOTO','',[
('0–3 s','«Un paciente manda por WhatsApp una foto del volante de su médico.»','Tú a cámara.'),
('3–12 s','(voz en off) «Antes: alguien la abría, la leía, la apuntaba a mano… o se quedaba perdida en el chat.»','Izquierda: foto perdida entre 50 mensajes.'),
('12–24 s','(voz en off) «Ahora el sistema la lee y la guarda en la ficha del paciente. Ojo: la lee, no diagnostica. Eso lo hace siempre el fisio.»','Derecha: la foto aparece en la ficha con el aviso «sin diagnóstico».'),
('24–32 s','«Comenta FOTO y te enseño cómo quedaría en tu clínica.»','Tú a cámara. Pastilla «Comenta FOTO».')]),
('07','"¿Y si la IA le da un consejo a mi paciente?"','Clínica de fisio','Madera','REGLAS','',[
('0–3 s','«"¿Y si la IA le da un consejo a mi paciente?" No puede. Te enseño por qué.»','Tú a cámara.'),
('3–14 s','(voz en off) «El asistente de esta clínica es de nivel uno: horario, precios y dirección. Nunca da consejos clínicos, ni mueve citas por su cuenta.»','Rótulo «NIVEL 1» y lista de lo que sí y lo que no.'),
('14–24 s','(voz en off) «Si alguien le pregunta "me duele la rodilla, ¿qué hago?", contesta que eso lo valora el fisio y avisa al equipo.»','Chat de ejemplo con esa pregunta.'),
('24–32 s','«La IA hace lo que le dejas. Ni más ni menos. Comenta REGLAS.»','Tú a cámara. Pastilla «Comenta REGLAS».')]),
('08','"Tendría que cambiar de programa de citas"','Clínicas','Terraza','PROGRAMA','',[
('0–3 s','«"Para poner esto tendría que cambiar de programa de citas." No. Mira.»','Tú a cámara.'),
('3–14 s','(voz en off) «La clínica sigue usando su programa de siempre. Nosotros copiamos la agenda cada 20 segundos, solo para leerla.»','Animación: agenda de la clínica → flecha → panel, con un reloj de 20 s.'),
('14–24 s','(voz en off) «No tocamos nada de lo que ya funciona. Solo añadimos lo que faltaba: contestar, recordar y avisar.»','Rótulo «SOLO LECTURA».'),
('24–32 s','«Comenta PROGRAMA y te digo si con el tuyo se puede.»','Tú a cámara. Pastilla «Comenta PROGRAMA».')]),
('09','El jueves mi sistema se equivocó','Obrador','Madera','FALLO','',[
('0–3 s','«El jueves, el sistema de un obrador se equivocó.»','Tú a cámara, serio.'),
('3–14 s','(voz en off) «Unas líneas de un pedido no se apuntaron. Podía haber faltado pan en una tienda.»','Pedido con líneas en rojo.'),
('14–24 s','(voz en off) «Lo vimos, lo arreglamos y le pusimos un aviso nuevo: si alguna vez falta una línea, el obrador se entera antes de hornear.»','Aviso «líneas perdidas» en el panel.'),
('24–32 s','«Los sistemas fallan. Lo importante es quién se entera primero. Comenta FALLO.»','Tú a cámara. Pastilla «Comenta FALLO».')]),
('10','Anular un pedido sin dejar una tienda sin pan','Obrador','Terraza','ANULAR','',[
('0–3 s','«"Anula lo de hoy." Tres palabras por WhatsApp.»','Tú a cámara.'),
('3–14 s','(voz en off) «Si el sistema se equivoca de tienda o de día, alguien se queda sin pan. Así que solo resta lo de hoy, de esa tienda.»','Chat «anula lo de hoy» → pedido de hoy tachado.'),
('14–24 s','(voz en off) «Y si tiene la más mínima duda, no anula nada: pregunta.»','Chat: «¿Te refieres al pedido de hoy de la tienda X?».'),
('24–32 s','«Una IA que pregunta antes de tocar algo vale más que una que acierta casi siempre. Comenta ANULAR.»','Tú a cámara. Pastilla «Comenta ANULAR».')]),
('11','¿Mejor mañana o tarde?','Clínica de fisio','Madera','MAÑANA','Confirma antes de publicar que el WhatsApp de la clínica ya está funcionando.',[
('0–3 s','«Le pides cita a una clínica por WhatsApp y te contesta con una pregunta. Y es la correcta.»','Tú a cámara.'),
('3–14 s','(voz en off) «"¿Te viene mejor mañana o tarde?" Y con eso te propone dos o tres huecos libres de verdad, de la agenda real.»','Chat con la pregunta y 3 huecos.'),
('14–24 s','(voz en off) «Tú eliges, y la cita la confirma el equipo de la clínica. Nada de ir y venir con veinte mensajes.»','Cita marcada «pendiente de confirmar» en el panel.'),
('24–32 s','«Comenta MAÑANA y te lo enseño funcionando.»','Tú a cámara. Pastilla «Comenta MAÑANA».')]),
('12','Te operan el martes. El viernes te preguntan qué tal.','Clínica de fisio','Terraza','CUIDAR','',[
('0–3 s','«Un paciente cuenta que le operan el martes. El viernes alguien le escribe para preguntarle qué tal. Nadie lo apuntó.»','Tú a cámara.'),
('3–14 s','(voz en off) «El sistema detecta que hay una operación y programa el seguimiento: a los tres días, a las nueve de la mañana.»','Chat: «me operan el martes» → aviso programado.'),
('14–24 s','(voz en off) «Un mensaje que no cuesta nada… y que un paciente no olvida.»','Mensaje de seguimiento con respuesta «¡qué detalle, gracias!».'),
('24–32 s','«Comenta CUIDAR si quieres esto en tu clínica.»','Tú a cámara. Pastilla «Comenta CUIDAR».')]),
('13','¿Quién lleva mi caso? Antes y ahora','Despacho','Madera','ABOGADO','',[
('0–3 s','«Firmas con un despacho y te preguntas: ¿quién lleva mi caso?»','Tú a cámara.'),
('3–12 s','(voz en off) «Antes: llamar, esperar, que te pasen con alguien…»','Izquierda: teléfono sonando sin respuesta.'),
('12–24 s','(voz en off) «Ahora, al poco de firmar, te llega la presentación de tu abogado: con su foto y su número de colegiado.»','Derecha: mensaje de presentación (datos inventados).'),
('24–32 s','«La confianza empieza el primer día. Comenta ABOGADO.»','Tú a cámara. Pastilla «Comenta ABOGADO».')]),
('14','La Navidad se compra después de las 8 de la tarde','Tiendas','Terraza','NOCHE','Dato de Mastercard SpendingPulse (27-11). Publicar antes de mediados de diciembre.',[
('0–3 s','«Casi una de cada cuatro compras de Navidad por internet en España se hace después de las ocho de la tarde.»','Tú a cámara. Rótulo «1 de cada 4 · +20:00».'),
('3–14 s','(voz en off) «Justo cuando tu tienda ya ha cerrado. Y el cliente pregunta por WhatsApp: "¿Tienes la talla M?", "¿Llega antes del 24?".»','Chats entrando a las 22:00.'),
('14–24 s','(voz en off) «Si nadie contesta, compra en otra tienda. Si contesta tu asistente, la venta es tuya.»','Pantalla partida: sin respuesta frente a respuesta al momento.'),
('24–32 s','«Comenta NOCHE y te digo cómo dejarlo listo antes de Navidad.»','Tú a cámara. Pastilla «Comenta NOCHE».')]),
('15','"Un bot no tiene tacto"','Todos','Madera','TACTO','',[
('0–3 s','«"Un bot no tiene tacto." Vale. Le he escrito enfadado, con una urgencia y con un problema personal.»','Tú a cámara.'),
('3–12 s','(voz en off) «Enfadado: no discute. Pide perdón y te pasa con una persona.»','Chat 1.'),
('12–20 s','(voz en off) «Urgencia: avisa al equipo y no se mueve hasta que alguien lo marca como revisado.»','Chat 2 y aviso «URGENTE».'),
('20–27 s','(voz en off) «Problema personal: deja de vender. Solo escucha y deriva.»','Chat 3.'),
('27–33 s','«El tacto también se programa. Comenta TACTO.»','Tú a cámara. Pastilla «Comenta TACTO».')]),
]
