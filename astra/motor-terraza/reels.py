# Configuración de los 10 reels de la terraza (árbol de Navidad)
A = '/home/claude/asr/'
R = {
 'cuidar': dict(derecho=True, edit=[(8.4, 'nadie', [('absolutamente', -0.75), ('nadie', 0)]), (12.5, 'a', ''), (12.6, 'que', '')], words=A + 'u1.json', vo=['b'], keys=['martes', 'viernes', 'nadie', 'tres', 'sistema', 'cuidar', 'olvida'],
     manual={'c': 'De esta forma se le envía este mensaje que no cuesta absolutamente nada, pero que el paciente no olvida.'},
     fix={'cuidar.': 'CUIDAR.'}, cta=dict(word='CUIDAR', user='fisio.marta_', when='3 min', y=360, at='quieres'), screens={'b': dict(title='Lo apunta solo', bg='fisio1')}),
 'vale': dict(derecho=True, words=A + 't2.json', vo=['b'], keys=['vale', 'entender', 'persona'], fix={'vale': 'VALE'},
     cta=dict(word='VALE', user='clinica.dentalsol', when='1 min', y=360), screens={'b': dict(title='¿Vale a qué?', bg=[(None, 'recep1'), ('duda', 'cuadros')])}),
 'movil': dict(derecho=True, words=A + 't3.json', vo=['c'], keys=['móvil', 'whatsapp', 'ficha', 'nadie'],
     cta=dict(word='MÓVIL', user='peluqueria.alba_', when='4 min', y=360), screens={'c': dict(title='Antes y ahora', bg=[(None, 'movil2'), ('ahora', 'fisio2')])}),
 'programa': dict(derecho=True, words=A + 't4.json', vo=['c'], keys=['no.', 'programa', 'contestar', 'recordar', 'avisar'], fix={'recientes': 'recurrentes'},
     cta=dict(word='PROGRAMA', user='fisioterapia.ruiz', when='2 min'), screens={'c': dict(title='Tu programa de siempre', bg=[(None, 'cuadros'), ('tocamos', 'fisio1')])}),
 'honesto': dict(derecho=True, words=A + 't5.json', vo=['b', 'c', 'd'], keys=['propósito', 'confianza', 'honesto', 'tiempo'], fix={'ella,': 'IA,'},
     cta=dict(word='HONESTO', user='estetica.nerea', when='5 min', y=360),
     screens={'b': dict(title='¿Y si fingiera ser una persona?', bg='movil2'), 'c': dict(title='Normativa europea', bg='cuadros'), 'd': dict(title='Lo que importa al cliente', bg='humo')}),
 'talla': dict(edit=[(13.6, 'si', 'sí')], words=A + 'n2.json', vo=['b', 'c'], keys=['talla', 'otra', 'vendido', 'alternativa', 'no.'],
     fix={'mitadla?': 'mi talla?', 'votado.': 'vendido.', 'bromo.': 'no.', 'repite:': 'se repite:'},
     cta=dict(word='TALLA', user='moda.lucia_', when='2 min', y=360), screens={'b': dict(title='Primer día de rebajas', bg='ropa1'), 'c': dict(title='Con un asistente', bg='cuadros')}),
 'publicar': dict(edit=[(18.4, 'sistema', '')], words=A + 'n3.json', vo=['b', 'c', 'd', 'e'], keys=['publicar', 'café', 'sistema', 'redes'],
     fix={'publicar.': 'PUBLICAR.'}, cta=dict(word='PUBLICAR', user='cafeteria.lola', when='3 min', piece='e'),
     screens={'b': dict(title='Cada mañana', bg='cuadros'), 'c': dict(title='Antes y ahora', bg='cafe1'), 'd': dict(title='', bg='humoclaro'), 'e': dict(title='¿Te lo montamos?', bg='humo')}),
 'examen': dict(words=A + 'n4.json', vo=['b', 'c'], keys=['exámenes', 'solos', 'avisa', 'importante', 'examen'], fix={'24-7,': '24/7,', 'examen.': 'EXAMEN.'},
     cta=dict(word='EXAMEN', user='inmo.carlos_', when='1 min'), screens={'b': dict(title='Sin que yo esté delante', bg='estudio1'), 'c': dict(title='Si algo falla', bg='cuadros')}),
 'expediente': dict(edit=[(2.9, 'podéis', '¿me podéis'), (6.6, 'una', 'esta')], words=A + 'n5.json', vo=['b', 'c', 'd'], keys=['expediente', 'enlace', 'papeles'],
     cta=dict(word='EXPEDIENTE', user='abogada.irene_', when='2 min', y=360),
     screens={'b': dict(title='El mensaje', bg='ley1'), 'c': dict(title='Antes', bg='cuadros'), 'd': dict(title='Ahora', bg='firma1')}),
 'permisos': dict(words=A + 'n6.json', vo=['b', 'c'], keys=['propósito', 'privacidad', 'usuario', 'permisos'],
     manual={}, fix={'una': 'una'}, cta=dict(word='PERMISOS', user='psico.andrea_', when='4 min'),
     screens={'b': dict(title='Cada uno ve lo suyo', bg='recep1'), 'c': dict(title='La privacidad, primero', bg='humo')}),
 'vuelve': dict(edit=[(2.3, 'sobre', 'sobre ti?'), (9.2, 'la', ''), (9.2, 'ia', ''), (21.8, 'cómo', 'como')], slack=0.55, words=A + 'm88.json', vo=['b', 'c', 'd'], keys=['cliente', 'navidad', 'molesto', 'silencio', 'reseña'], fix={'como': 'cómo', 'ti?': 'ti?'},
     cta=dict(word='VUELVE', user='abogado.sergio_', when='3 min', y=360),
     screens={'b': dict(title='Después de firmar', bg='firma2'), 'c': dict(title='La IA lee cómo está', bg='humoclaro'), 'd': dict(title='Antes de la mala reseña', bg='ley2')}),
 'hoja': dict(words=A + 'm90.json', vo=['c', 'd'], keys=['autodestruye', 'obrador', 'caduca', 'hoja'], fix={'orador': 'obrador', 'once,': '11,'},
     cta=dict(word='HOJA', user='obrador.santiago_', when='2 min', y=360), screens={'c': dict(title='Cada noche a las 11', bg='horno1'), 'd': dict(title='El enlace caduca', bg='cuadros')}),
 'pedido': dict(edit=[(15.0, 'no', '')], words=A + 'm91.json', vo=['b', 'c'], keys=['borra', 'pan', 'duda', 'pregunta', 'pedido'], fix={'trabajando.': 'trabajando.'},
     cta=dict(word='PEDIDO', user='panaderia.elena', when='1 min', y=360), screens={'b': dict(title='Solo lo de hoy', bg='pan1'), 'c': dict(title='¿Y si duda?', bg='humo')}),
 'papel': dict(words=A + 'm92.json', vo=['b', 'c'], keys=['firmar', 'casa', 'móvil', 'antes', 'papel'], fix={'a': ''},
     cta=dict(word='PAPEL', user='psicologia.clara_', when='4 min', y=360), screens={'b': dict(title='Antes de llegar', bg='sofa1'), 'c': dict(title='La primera sesión', bg='psico1')}),
}

def stack(m, items, end, y0=560, gap=24):
    y = y0
    for t0, kind, d in items:
        spr = m.NP(m.card(kind, d)); h = spr.shape[0]
        m.add(t0, end, spr, y + h / 2 - 40, screen=True, sfx=d.get('sfx', 'toque'), vol=d.get('vol', 0.32))
        y += h - 80 + gap
def top(m, t0, t1, kind, d, y=320):
    if 'size' in d: d = dict(d, size=int(d['size'] * 1.2))
    spr = m.NP(m.card(kind, d)); m.add(t0, t1, spr, y, screen=False, sfx=d.get('sfx', 'toque'), vol=d.get('vol', 0.3))

def build(m):
    K = m.K; T = m.T; pe = m.pend; ps = m.pstart
    if K == 'cuidar':
        top(m, T('martes') - 0.3, T('viernes') - 0.05, 'bubble', dict(txt='El martes me operan de la rodilla 🙏'.replace(' 🙏', ''), side='in', who='Paciente', hora='Lun 18:40', sfx='aviso'))
        top(m, T('viernes') - 0.05, pe('a'), 'bubble', dict(txt='¡Hola! ¿Qué tal fue la operación? ¿Cómo va esa rodilla?', side='out', who='Clínica', hora='Vie 09:00', sfx='aviso'))
        stack(m, [(T('operación', 1, 'b') - 0.1, 'row', dict(ini='R', title='Operación de rodilla', sub='martes · detectada en el chat', mark='ok')),
                  (T('programa', 1, 'b') - 0.05, 'row', dict(logo=True, title='Seguimiento programado', sub='mensaje de «¿qué tal fue?»', right='vie 09:00')),
                  (T('dentro') - 0.05, 'pill', dict(txt='+3 días', size=56))], pe('b'))
        top(m, T('nada', 1, 'c'), pe('c'), 'pill', dict(txt='Coste: 0 €', style='white', size=50))
        top(m, T('25') - 0.05, pe('d'), 'row', dict(ini='25', title='25 mensajes más ese día', sub='y este no se olvida', mark='ok', col=(255, 236, 200)))
    elif K == 'vale':
        top(m, T('vale') - 0.1, pe('a'), 'bubble', dict(txt='vale', side='in', who='Paciente', hora='10:14', sfx='aviso'))
        e = pe('b')
        stack(m, [(T('recordatorio') - 0.1, 'bubble', dict(txt='Recordatorio: tu cita es mañana jueves a las 10:00. ¿Nos confirmas?', side='out', who='Clínica', hora='09:00')),
                  (T('cita', 1, 'b') - 0.05, 'bubble', dict(txt='vale', side='in', who='Paciente', hora='10:14', sfx='aviso')),
                  (T('marca') - 0.05, 'row', dict(ini='J', title='Jueves 10:00 · Confirmada', sub='recordatorio + cita + paciente', mark='ok')),
                  (T('duda') - 0.05, 'row', dict(ini='?', title='¿Duda? No se la inventa', sub='no marca nada', col=(255, 236, 200))),
                  (T('avisa') - 0.1, 'row', dict(logo=True, title='Aviso al equipo', sub='«no puedo ir»: lo ve una persona', right='ahora', sfx='aviso'))], e, y0=490, gap=8)
        top(m, T('fácil') - 0.1, pe('c'), 'pill', dict(txt='Contestar es fácil', style='white', size=46))
        top(m, T('difícil') - 0.05, pe('c') + 0.01, 'pill', dict(txt='Entender es lo difícil', size=46), y=480)
    elif K == 'movil':
        top(m, T('móvil') - 0.1, pe('a'), 'row', dict(ini='1', title='Un único móvil', sub='de mano en mano', mark='x', col=(255, 220, 220)))
        top(m, T('whatsapp') - 0.1, pe('b'), 'row', dict(ini='W', title='El mismo WhatsApp', sub='en el ordenador de cada uno', mark='ok'))
        e = pe('c')
        stack(m, [(T('antes', 1, 'c') - 0.05, 'row', dict(ini='?', title='Antes: ¿quién contestó?', sub='nadie más sabía qué se dijo', mark='x', col=(255, 220, 220))),
                  (T('ahora', 1, 'c') - 0.05, 'row', dict(ini='L', title='Laura · Recepción', sub='«Te esperamos el lunes» — Laura', right='10:02')),
                  (T('notas') - 0.1, 'row', dict(ini='C', title='Carlos · Fisio', sub='🎤 nota de voz 0:24'.replace('🎤 ', ''), right='10:05')),
                  (T('ficha') - 0.1, 'row', dict(logo=True, title='Todo en la ficha del paciente', sub='conversación completa', mark='ok'))], e)
    elif K == 'programa':
        top(m, T('necesitaría') - 0.2, pe('a'), 'bubble', dict(txt='«Para poner esto tendría que cambiar de programa de citas»', side='in', who='Objeción', hora='', sfx='aviso'))
        top(m, ps('b'), pe('b'), 'pill', dict(txt='No.', style='red', size=70), y=330)
        e = pe('c')
        stack(m, [(T('clínica', 1, 'c') - 0.05, 'row', dict(ini='📅'.replace('📅', 'P'), title='Tu programa de citas', sub='el de siempre, sin cambiarlo', mark='ok')),
                  (T('copiamos') - 0.05, 'row', dict(logo=True, title='Copia de la agenda', sub='cada pocos segundos, solo lectura', right='en vivo')),
                  (T('tocamos') - 0.05, 'pill', dict(txt='No tocamos nada', style='white', size=48)),
                  (T('contestar', 1, 'c') - 0.05, 'pill', dict(txt='Contestar', mark='ok', size=44)),
                  (T('recordar') - 0.05, 'pill', dict(txt='Recordar', mark='ok', size=44)),
                  (T('recordar') + 0.3, 'pill', dict(txt='Avisar', mark='ok', size=44))], e, y0=520, gap=10)
    elif K == 'honesto':
        top(m, T('dicen', 1, 'a') - 0.1, pe('a'), 'bubble', dict(txt='¡Hola! Soy el asistente virtual (IA) de la clínica. ¿En qué te ayudo?', side='in', who='Asistente', hora='18:02', sfx='aviso'))
        stack(m, [(T('podríamos') - 0.05, 'row', dict(ini='?', title='Parecer una persona', sub='sin decir que es una IA', mark='x', col=(255, 220, 220))),
                  (T('descubre') - 0.1, 'row', dict(ini='!', title='El cliente lo descubre', sub='y se pierde su confianza', col=(255, 236, 200)))], pe('b'))
        stack(m, [(T('avisar', 1, 'c') - 0.1, 'row', dict(ini='EU', title='Hay que avisar', sub='de que hablas con una IA', mark='ok'))], pe('c'))
        stack(m, [(T('tiempo') - 0.1, 'pill', dict(txt='Que le contesten a tiempo', mark='ok', size=46)),
                  (T('quien', 1, 'd') - 0.05, 'pill', dict(txt='No quién le contesta', style='white', size=46))], pe('d'))
        top(m, T('honesto', 1, 'e') - 0.1, pe('e'), 'pill', dict(txt='Honesto > fingir', size=56))
    elif K == 'talla':
        top(m, T('pregunta') - 0.1, pe('a'), 'bubble', dict(txt='¿Tenéis esta camisa en la M?', side='in', who='Cliente', hora='10:31', sfx='aviso'))
        stack(m, [(T('tarda') - 0.05, 'row', dict(ini='⏱'.replace('⏱', '3h'), title='La tienda tarda en contestar', sub='3 horas sin respuesta', col=(255, 236, 200))),
                  (T('otra', 1, 'b') - 0.05, 'row', dict(ini='✗'.replace('✗', 'X'), title='Ya ha comprado en otra tienda', mark='x', col=(255, 220, 220))),
                  (T('mañana') - 0.05, 'pill', dict(txt='Hoy sin contestar = vendido mañana', style='white', size=40))], pe('b'))
        stack(m, [(T('stock') - 0.05, 'row', dict(ini='M', title='Camisa azul · talla M', sub='stock: 0 · verde M: 2', right='agotada', rcol=(220, 60, 60))),
                  (T('propone') - 0.1, 'bubble', dict(txt='En azul se ha agotado la M, pero la tenemos en verde en tu talla. ¿Te la reservo?', side='out', who='Tienda', hora='10:31', sfx='aviso'))], pe('c'))
        top(m, T('cierra') - 0.05, pe('d'), 'pill', dict(txt='Un «no» cierra la venta', style='red', size=44))
        top(m, T('alternativa') - 0.05, pe('d') + 0.01, 'pill', dict(txt='Una alternativa la salva', mark='ok', size=44), y=470)
    elif K == 'publicar':
        top(m, T('publicar', 1, 'a') - 0.05, pe('a'), 'row', dict(ini='📱'.replace('📱', 'IG'), title='Publicar en redes', sub='ya no tiene que acordarse', mark='ok'))
        stack(m, [(T('recibe', 1, 'b') - 0.05, 'bubble', dict(txt='Buenos días. Aquí tienes el vídeo de hoy, listo para subir.', side='in', who='Astra', hora='08:30', sfx='aviso')),
                  (T('texto', 1, 'b') - 0.05, 'row', dict(ini='▶'.replace('▶', 'V'), title='video-del-dia.mp4', sub='+ texto del post listo', right='0:28')),
                  (T('revisa', 1, 'b') + 0.1, 'pill', dict(txt='Publicado', mark='ok', size=48))], pe('b'))
        stack(m, [(T('antes', 1, 'c') - 0.05, 'row', dict(ini='?', title='«Ya lo haré en otro momento»', mark='x', col=(255, 220, 220))),
                  (T('ahora', 1, 'c') - 0.05, 'row', dict(ini='2', title='Dos minutos con el café', sub='revisar y publicar', mark='ok'))], pe('c'))
        stack(m, [(T('constancia') - 0.05, 'big', dict(txt='La constancia no es\nfuerza de voluntad', size=84, col=(12, 20, 48))),
                  (T('sistema', 1, 'd') - 0.05, 'pill', dict(txt='= un sistema', size=60))], pe('d'), y0=700)
    elif K == 'examen':
        top(m, T('exámenes') - 0.1, pe('a'), 'pill', dict(txt='Mes de exámenes', style='white', size=50))
        stack(m, [(T('atienden') - 0.05, 'pill', dict(txt='Atienden', mark='ok', size=50)),
                  (T('apuntan') - 0.05, 'pill', dict(txt='Apuntan', mark='ok', size=50)),
                  (T('avisan') - 0.05, 'pill', dict(txt='Avisan', mark='ok', size=50))], pe('b'), y0=620, gap=30)
        stack(m, [(T('falla', 1, 'c') - 0.05, 'row', dict(ini='!', title='Algo falla', sub='y yo, estudiando', mark='x', col=(255, 220, 220))),
                  (T('aviso') - 0.1, 'row', dict(logo=True, title='Aviso: algo ha fallado', sub='qué ha fallado y dónde', right='ahora', rcol=(220, 60, 60), sfx='aviso'))], pe('c'))
        top(m, T('avisa', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Un buen sistema avisa', size=50))
    elif K == 'expediente':
        top(m, T('despacho') - 0.1, pe('a'), 'pill', dict(txt='Despacho de abogados', style='white', size=48))
        stack(m, [(ps('b') + 0.05, 'bubble', dict(txt='¿Me podéis mandar todos los documentos de mi caso antes de esta tarde?', side='in', who='Cliente', hora='12:47', sfx='aviso'))], pe('b'), y0=700)
        stack(m, [(T('buscar') - 0.05, 'file', dict(name='contrato_honorarios.pdf', size='2,4 MB')),
                  (T('archivo') , 'file', dict(name='demanda_firmada.pdf', size='8,1 MB')),
                  (T('adjuntarlos') - 0.05, 'file', dict(name='pruebas_documentales.pdf', size='14,7 MB')),
                  (T('pese') - 0.1, 'pill', dict(txt='Correo: demasiado pesado', style='red', size=42, sfx='golpe'))], pe('c'))
        stack(m, [(T('enlace') - 0.1, 'row', dict(logo=True, title='Enlace privado', sub='expediente completo', mark='ok')),
                  (T('descarga') - 0.05, 'pill', dict(txt='Descargar todo', mark='ok', size=48))], pe('d'))
        top(m, T('perseguir') - 0.1, T('comenta') - 0.1, 'pill', dict(txt='Sin perseguir papeles', size=50))
    elif K == 'permisos':
        top(m, T('notas') - 0.1, pe('a'), 'row', dict(ini='🔒'.replace('🔒', 'R'), title='Notas de la psicóloga', sub='recepción: sin acceso', mark='x', col=(255, 220, 220)))
        stack(m, [(T('usuario') - 0.05, 'row', dict(ini='R', title='Recepción', sub='solo la agenda', mark='ok')),
                  (T('psicóloga', 1, 'b') - 0.05, 'row', dict(ini='P', title='Psicóloga', sub='sus pacientes y sus notas', mark='ok'))], pe('b'))
        stack(m, [(T('sensibles') - 0.1, 'pill', dict(txt='Datos sensibles', style='white', size=50)),
                  (T('primero') - 0.05, 'pill', dict(txt='Lo primero que se diseña', mark='ok', size=46))], pe('c'), y0=640)
        top(m, T('privacidad', 1, 'd') - 0.3, T('comenta') - 0.1, 'pill', dict(txt='Privacidad antes que IA', size=50))
    elif K == 'vuelve':
        top(m, T('cliente') - 0.1, pe('a'), 'row', dict(ini='1', title='1 año después de contratarte', sub='¿sabe algo de ti?', col=(255, 236, 200)))
        n = [('tres', 'A los 3 días'), ('12', 'A los 12 días'), ('meses', 'A los 3 meses'), ('año', 'Al año'), ('navidad', 'En Navidad')]
        stack(m, [(T(w, 1, 'b') - (0.4 if w == 'navidad' else 0.05), 'row', dict(ini=str(i + 1), title=x, sub='mensaje enviado', mark='ok')) for i, (w, x) in enumerate(n)], pe('b'), y0=540, gap=16)
        stack(m, [(ps('c') + 0.1, 'bubble', dict(txt='La verdad, no estoy nada contento. Nadie me coge el teléfono', side='in', who='Cliente', hora='11:20', sfx='aviso')),
                  (T('bien') - 0.05, 'pill', dict(txt='Bien', style='white', size=44)),
                  (T('normal') - 0.05, 'pill', dict(txt='Normal', style='white', size=44)),
                  (T('molesto', 1, 'c') - 0.05, 'pill', dict(txt='Molesto', style='red', size=52))], pe('c'))
        stack(m, [(T('avisa') - 0.05, 'row', dict(logo=True, title='Aviso al equipo', sub='cliente molesto: llamadle hoy', right='ahora', rcol=(220, 60, 60), sfx='aviso')),
                  (T('reseña') - 0.3, 'pill', dict(txt='Mala reseña evitada', mark='ok', size=46))], pe('d'))
        top(m, T('silencio') - 0.3, pe('e'), 'pill', dict(txt='Se van en silencio', size=48))
    elif K == 'hoja':
        top(m, T('autodestruye') - 0.1, pe('a'), 'row', dict(ini='24', title='Se autodestruye en 24 h', sub='hoja-de-produccion', right='23:59:58', rcol=(220, 60, 60), col=(255, 220, 220)))
        top(m, T('obradores') - 0.1, pe('b'), 'pill', dict(txt='Un obrador de pan', style='white', size=48))
        stack(m, [(T('hoja', 1, 'c') - 0.1, 'file', dict(name='hoja_produccion_martes.pdf', size='23:00')),
                  (T('siguiente') - 0.1, 'row', dict(ini='B', title='Barra 110 · Integral 44', sub='pedidos de mañana, por producto')),
                  (T('manda') - 0.05, 'row', dict(logo=True, title='Enviada al obrador', sub='con enlace privado', right='23:00', sfx='aviso'))], pe('c'))
        stack(m, [(T('enlace', 1, 'd') - 0.05, 'row', dict(ini='1', title='Enlace válido 1 día', sub='pedidos y clientes', mark='ok')),
                  (T('caduca') - 0.05, 'row', dict(ini='X', title='Enlace caducado', sub='ya no se puede abrir', mark='x', col=(255, 220, 220))),
                  (T('circulando') - 0.1, 'pill', dict(txt='Nada circulando por ahí', style='white', size=44))], pe('d'))
        top(m, T('guardar') - 0.1, pe('e'), 'pill', dict(txt='Mejor no guardarlo', size=48))
    elif K == 'pedido':
        top(m, T('borra') - 0.05, pe('a'), 'bubble', dict(txt='Borra lo de hoy', side='in', who='Tienda Centro', hora='07:12', sfx='aviso'))
        stack(m, [(T('tienda', 1, 'b') - 0.05, 'row', dict(ini='?', title='¿Otra tienda? ¿Otro día?', sub='alguien se queda sin pan', mark='x', col=(255, 220, 220))),
                  (T('resta') - 0.05, 'row', dict(ini='C', title='Tienda Centro · hoy', sub='pedido restado', mark='ok')),
                  (T('esa') - 0.05, 'row', dict(ini='N', title='El resto de tiendas', sub='sin cambios', mark='ok'))], pe('b'))
        stack(m, [(T('duda') - 0.05, 'row', dict(ini='?', title='Hay una duda', sub='no anula nada', col=(255, 236, 200))),
                  (T('pregunta', 1, 'c') - 0.05, 'bubble', dict(txt='¿Te refieres al pedido de hoy de Tienda Centro?', side='out', who='Asistente', hora='07:12', sfx='aviso'))], pe('c'))
        top(m, T('pregunta', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Pregunta antes de tocar', size=46))
    elif K == 'papel':
        top(m, T('empezar') - 0.1, pe('a'), 'row', dict(ini='F', title='Firma aquí… y aquí', sub='antes de la primera sesión', mark='x', col=(255, 220, 220)))
        stack(m, [(T('consentimiento') - 0.1, 'file', dict(name='consentimiento_informado.pdf', size='enviado')),
                  (T('lee') - 0.05, 'row', dict(ini='1', title='Lo lee tranquilo en casa', sub='antes de la cita', mark='ok')),
                  (T('firma', 1, 'b') - 0.05, 'row', dict(ini='2', title='Lo firma desde el móvil', sub='sin papeles en recepción', mark='ok'))], pe('b'))
        stack(m, [(T('ficha') - 0.1, 'row', dict(logo=True, title='Guardado en su ficha', sub='consentimiento firmado', mark='ok')),
                  (T('importante') - 0.1, 'pill', dict(txt='Empieza por lo importante', size=46))], pe('c'))
        top(m, T('antes', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Antes de llegar, hecho', mark='ok', size=42))
