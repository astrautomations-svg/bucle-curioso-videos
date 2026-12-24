# Configuración de los 10 reels de la terraza (árbol de Navidad)
A = '/home/claude/asr/'
R = {
 'cuidar': dict(brazo=931, cuello=320, escenas=[(9.73, 15.3)], edit=[(8.4, 'nadie', [('absolutamente', -0.75), ('nadie', 0)]), (12.5, 'a', ''), (12.6, 'que', '')], words=A + 'u1b.json', vo=['b'], keys=['martes', 'viernes', 'nadie', 'tres', 'sistema', 'cuidar', 'olvida'],
     manual={'c': 'De esta forma se le envía este mensaje que no cuesta absolutamente nada, pero que el paciente no olvida.'},
     fix={'cuidar.': 'CUIDAR.'}, cta=dict(word='CUIDAR', user='fisio.marta_', when='3 min', x=547, w=930, abajo=580), screens={'b': dict(bg='fisio1')}),
 'vale': dict(escenas=[(3.6, 14.57)], words=A + 't2.json', vo=['b'], keys=['vale', 'entender', 'persona'], fix={'vale': 'VALE'},
     cta=dict(word='VALE', user='clinica.dentalsol', when='1 min', x=547, w=920, abajo=550), screens={'b': dict(bg=[(None, 'recep1'), ('duda', 'cuadros')])}),
 'movil': dict(edit=[(5.8, 'otro', [('y al otro', -0.36)])], escenas=[(0, 20.47)], words=A + 't3.json', vo=['c'], keys=['móvil', 'whatsapp', 'ficha', 'nadie'],
     cta=dict(word='MÓVIL', user='peluqueria.alba_', when='4 min', x=547, w=850, abajo=565), screens={'c': dict(bg=[(None, 'recep1'), ('ahora', 'fisio2')])}),
 'programa': dict(escenas=[(9.93, 19.5)], words=A + 't4.json', vo=['c'], keys=['no.', 'programa', 'contestar', 'recordar', 'avisar'], fix={'recientes': 'recurrentes'},
     cta=dict(word='PROGRAMA', user='fisioterapia.ruiz', when='2 min', x=590, y=1525), screens={'c': dict(bg=[(None, 'cuadros'), ('tocamos', 'fisio1')])}),
 'honesto': dict(escenas=[(4.73, 20.5)], words=A + 't5.json', vo=['b', 'c', 'd'], keys=['propósito', 'confianza', 'honesto', 'tiempo'], fix={'ella,': 'IA,'},
     cta=dict(word='HONESTO', user='estetica.nerea', when='5 min', x=577, w=880, abajo=540),
     screens={'b': dict(bg='movil2'), 'c': dict(bg='cuadros'), 'd': dict(bg='humo')}),
 'talla': dict(escenas=[(3.33, 14.51)], edit=[(13.6, 'si', 'sí')], words=A + 'n2b.json', vo=['b', 'c'], keys=['talla', 'otra', 'vendido', 'alternativa', 'no.'],
     fix={'mitadla?': 'mi talla?', 'votado.': 'vendido.', 'bromo.': 'no.', 'repite:': 'se repite:'},
     cta=dict(word='TALLA', user='moda.lucia_', when='2 min', x=577, w=830, abajo=550), screens={'b': dict(bg='ropa1'), 'c': dict(bg='cuadros')}),
 'publicar': dict(escenas=[(6, 17.74)], words=A + 'n3b.json', vo=['b', 'c', 'd'], keys=['publicar', 'café', 'sistema', 'redes'],
     fix={'publicar.': 'PUBLICAR.'}, cta=dict(word='PUBLICAR', user='cafeteria.lola', when='3 min', piece='f', x=565, w=920, abajo=540),
     screens={'b': dict(bg='cuadros'), 'c': dict(bg='cafe1'), 'd': dict(bg='humoclaro')}),
 'examen': dict(escenas=[(3.33, 12.17)], words=A + 'n4.json', vo=['b', 'c'], keys=['exámenes', 'solos', 'avisa', 'importante', 'examen'], fix={'24-7,': '24/7,', 'examen.': 'EXAMEN.'},
     cta=dict(word='EXAMEN', user='inmo.carlos_', when='1 min', x=555, y=1505), screens={'b': dict(bg='estudio1'), 'c': dict(bg='cuadros')}),
 'expediente': dict(escenas=[(2.67, 13.81)], edit=[(13.79, 'sola', 'sola vez')], words=A + 'n5b.json', vo=['b', 'c', 'd'], keys=['expediente', 'enlace', 'papeles'],
     cta=dict(word='EXPEDIENTE', user='abogada.irene_', when='2 min', x=555, w=930, abajo=523),
     screens={'b': dict(bg='ley1'), 'c': dict(bg='cuadros'), 'd': dict(bg='firma1')}),
 'permisos': dict(escenas=[(6.53, 17.14)], edit=[(16.6, 'que', [('que', 0), ('hay', 0.13), ('que', 0.26)])], words=A + 'n6.json', vo=['b', 'c'], keys=['propósito', 'privacidad', 'usuario', 'permisos'],
     manual={}, fix={'una': 'una'}, cta=dict(word='PERMISOS', user='psico.andrea_', when='4 min', x=585, y=1520),
     screens={'b': dict(bg='recep1'), 'c': dict(bg='humo')}),
 'vuelve': dict(escenas=[(0, 16.34)], edit=[(2.3, 'sobre', 'sobre ti?'), (9.2, 'la', ''), (9.2, 'ia', ''), (21.8, 'cómo', 'como')], slack=0.55, words=A + 'm88.json', vo=['b', 'c', 'd'], keys=['cliente', 'navidad', 'molesto', 'silencio', 'reseña'], fix={'como': 'cómo', 'ti?': 'ti?'},
     cta=dict(word='VUELVE', user='abogado.sergio_', when='3 min', x=535, w=790, abajo=540),
     screens={'b': dict(bg='firma2'), 'c': dict(bg='humoclaro'), 'd': dict(bg='ley2')}),
 'hoja': dict(escenas=[(0, 3.5), (7.4, 17.04)], words=A + 'm90.json', vo=['c', 'd'], keys=['autodestruye', 'obrador', 'caduca', 'hoja'], fix={'orador': 'obrador', 'once,': '11,'},
     cta=dict(word='HOJA', user='obrador.santiago_', when='2 min', x=560, w=900, abajo=520), screens={'c': dict(bg='horno1'), 'd': dict(bg='cuadros')}),
 'pedido': dict(escenas=[(7.03, 17.27)], edit=[(15.0, 'no', '')], words=A + 'm91.json', vo=['b', 'c'], keys=['borra', 'pan', 'duda', 'pregunta', 'pedido'], fix={'trabajando.': 'trabajando.'},
     cta=dict(word='PEDIDO', user='panaderia.elena', when='1 min', x=560, w=820, abajo=560), screens={'b': dict(bg='pan1'), 'c': dict(bg='humo')}),
 'papel': dict(escenas=[(0, 13.2)], words=A + 'm92b.json', vo=['b', 'c'], keys=['firmar', 'casa', 'móvil', 'antes', 'papel'], fix={'a': ''},
     cta=dict(word='PAPEL', user='psicologia.clara_', when='4 min', x=564, w=900, abajo=550), screens={'b': dict(bg='sofa1'), 'c': dict(bg='psico1')}),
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
        top(m, T('nada', 1, 'c'), pe('c'), 'pill', dict(txt='Coste: 0 €', style='white', size=50))
        top(m, T('25') - 0.05, pe('d'), 'row', dict(ini='25', title='25 mensajes más ese día', sub='y este no se olvida', mark='ok', col=(255, 236, 200)))
    elif K == 'vale':
        top(m, T('vale') - 0.1, pe('a'), 'bubble', dict(txt='vale', side='in', who='Paciente', hora='10:14', sfx='aviso'))
        e = pe('b')
        top(m, T('fácil') - 0.1, pe('c'), 'pill', dict(txt='Contestar es fácil', style='white', size=46))
        top(m, T('difícil') - 0.05, pe('c') + 0.01, 'pill', dict(txt='Entender es lo difícil', size=46), y=480)
    elif K == 'movil':
        pass
    elif K == 'programa':
        top(m, T('necesitaría') - 0.2, pe('a'), 'bubble', dict(txt='«Para poner esto tendría que cambiar de programa de citas»', side='in', who='Objeción', hora='', sfx='aviso'))
        top(m, ps('b'), pe('b') - 0.25, 'pill', dict(txt='No.', style='red', size=70), y=330)
        e = pe('c')
        pass
    elif K == 'honesto':
        top(m, T('dicen', 1, 'a') - 0.1, pe('a'), 'bubble', dict(txt='¡Hola! Soy el asistente virtual (IA) de la clínica. ¿En qué te ayudo?', side='in', who='Asistente', hora='18:02', sfx='aviso'))
        top(m, T('honesto', 1, 'e') - 0.1, pe('e'), 'pill', dict(txt='Honesto > fingir', size=56))
    elif K == 'talla':
        top(m, T('pregunta') - 0.1, pe('a'), 'bubble', dict(txt='¿Tenéis esta camisa en la M?', side='in', who='Cliente', hora='10:31', sfx='aviso'))
        top(m, T('cierra') - 0.05, pe('d'), 'pill', dict(txt='Un «no» cierra la venta', style='red', size=44))
        top(m, T('alternativa') - 0.05, pe('d') + 0.01, 'pill', dict(txt='Una alternativa la salva', mark='ok', size=44), y=470)
    elif K == 'publicar':
        top(m, T('publicar', 1, 'a') - 0.05, pe('a'), 'row', dict(ini='📱'.replace('📱', 'IG'), title='Publicar en redes', sub='ya no tiene que acordarse', mark='ok'))
    elif K == 'examen':
        top(m, T('exámenes') - 0.1, pe('a'), 'pill', dict(txt='Mes de exámenes', style='white', size=50))
        top(m, T('avisa', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Un buen sistema avisa', size=50))
    elif K == 'expediente':
        top(m, T('despacho') - 0.1, pe('a'), 'pill', dict(txt='Despacho de abogados', style='white', size=48))
        top(m, T('perseguir') - 0.1, T('comenta') - 0.1, 'pill', dict(txt='Sin perseguir papeles', size=50))
    elif K == 'permisos':
        top(m, T('notas') - 0.1, pe('a'), 'row', dict(ini='🔒'.replace('🔒', 'R'), title='Notas de la psicóloga', sub='recepción: sin acceso', mark='x', col=(255, 220, 220)))
        top(m, T('privacidad', 1, 'd') - 0.3, T('comenta') - 0.1, 'pill', dict(txt='Privacidad antes que IA', size=50))
    elif K == 'vuelve':
        top(m, T('silencio') - 0.3, pe('e'), 'pill', dict(txt='Se van en silencio', size=48))
    elif K == 'hoja':
        top(m, T('obradores') - 0.1, pe('b'), 'pill', dict(txt='Un obrador de pan', style='white', size=48))
        top(m, T('guardar') - 0.1, pe('e'), 'pill', dict(txt='Mejor no guardarlo', size=48))
    elif K == 'pedido':
        top(m, T('borra') - 0.05, pe('a'), 'bubble', dict(txt='Borra lo de hoy', side='in', who='Tienda Centro', hora='07:12', sfx='aviso'))
        top(m, T('pregunta', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Pregunta antes de tocar', size=46))
    elif K == 'papel':
        top(m, T('antes', 1, 'd') - 0.1, pe('d'), 'pill', dict(txt='Antes de llegar, hecho', mark='ok', size=42))
