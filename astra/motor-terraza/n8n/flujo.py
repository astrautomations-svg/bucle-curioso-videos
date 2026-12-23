import json
def nodo(n,t,v,x,y,p={}): return dict(parameters=p,name=n,type=t,typeVersion=v,position=[x,y],id=n)
B='n8n-nodes-base.';L='@n8n/n8n-nodes-langchain.'
programa=dict(name='Clínica · agenda y WhatsApp',nodes=[
 nodo('Cada 20 segundos',B+'scheduleTrigger',1.2,0,0,{'rule':{'interval':[{'field':'seconds','secondsInterval':20}]}}),
 nodo('Leer agenda',B+'httpRequest',4.2,220,0,{'url':'https://agenda.ejemplo/api/citas','options':{}}),
 nodo('Guardar copia',B+'postgres',2.6,440,0,{'operation':'upsert'}),
 nodo('Asistente',L+'agent',1.7,660,0,{}),
 nodo('Modelo',L+'lmChatOpenAi',1.2,620,220,{}),nodo('Memoria',L+'memoryPostgresChat',1.3,780,220,{}),
 nodo('Contestar',B+'whatsApp',1,1040,-200,{'operation':'send','phoneNumberId':'1','recipientPhoneNumber':'34600000000','textBody':'x'}),
 nodo('Recordar',B+'whatsApp',1,1040,0,{'operation':'send','phoneNumberId':'1','recipientPhoneNumber':'34600000000','textBody':'x'}),
 nodo('Avisar al equipo',B+'telegram',1.2,1040,200,{'chatId':'1','text':'x'})],
 connections={'Cada 20 segundos':{'main':[[{'node':'Leer agenda','type':'main','index':0}]]},'Leer agenda':{'main':[[{'node':'Guardar copia','type':'main','index':0}]]},'Guardar copia':{'main':[[{'node':'Asistente','type':'main','index':0}]]},
 'Asistente':{'main':[[{'node':x,'type':'main','index':0} for x in ('Contestar','Recordar','Avisar al equipo')]]},'Modelo':{'ai_languageModel':[[{'node':'Asistente','type':'ai_languageModel','index':0}]]},'Memoria':{'ai_memory':[[{'node':'Asistente','type':'ai_memory','index':0}]]}},active=False,settings={},pinData={})

vale=dict(name='Clínica · respuestas a recordatorios',nodes=[
 nodo('Llega un WhatsApp',B+'whatsAppTrigger',1,0,0,{'updates':['messages']}),
 nodo('Buscar recordatorio',B+'postgres',2.6,220,0,{'operation':'select'}),
 nodo('Asistente',L+'agent',1.7,440,0,{}),
 nodo('Modelo',L+'lmChatOpenAi',1.2,440,220,{}),
 nodo('¿Está claro?',B+'if',2.2,800,0,{}),
 nodo('Marcar la cita',B+'postgres',2.6,1040,-110,{'operation':'update'}),
 nodo('Avisar al equipo',B+'telegram',1.2,1040,110,{'chatId':'1','text':'x'})],
 connections={'Llega un WhatsApp':{'main':[[{'node':'Buscar recordatorio','type':'main','index':0}]]},'Buscar recordatorio':{'main':[[{'node':'Asistente','type':'main','index':0}]]},'Asistente':{'main':[[{'node':'¿Está claro?','type':'main','index':0}]]},
 '¿Está claro?':{'main':[[{'node':'Marcar la cita','type':'main','index':0}],[{'node':'Avisar al equipo','type':'main','index':0}]]},'Modelo':{'ai_languageModel':[[{'node':'Asistente','type':'ai_languageModel','index':0}]]}},active=False,settings={},pinData={})

def cad(*n): return {a:{'main':[[{'node':b,'type':'main','index':0}]]} for a,b in zip(n,n[1:])}
WAP={'operation':'send','phoneNumberId':'1','recipientPhoneNumber':'34600000000','textBody':'x'}
examen=dict(name='Asistente de WhatsApp',nodes=[
 nodo('Llega un WhatsApp',B+'whatsAppTrigger',1,0,0,{'updates':['messages']}),nodo('Asistente',L+'agent',1.7,220,0,{}),nodo('Modelo',L+'lmChatOpenAi',1.2,220,220,{}),
 nodo('Atender',B+'whatsApp',1,560,0,WAP),nodo('Apuntar',B+'postgres',2.6,780,0,{'operation':'insert'}),nodo('Avisar',B+'telegram',1.2,1000,0,{'chatId':'1','text':'x'})],
 connections={**cad('Llega un WhatsApp','Asistente','Atender','Apuntar','Avisar'),'Modelo':{'ai_languageModel':[[{'node':'Asistente','type':'ai_languageModel','index':0}]]}},active=False,settings={},pinData={})
vuelve=dict(name='Seguimiento tras la firma',nodes=[
 nodo('Contesta el cliente',B+'whatsAppTrigger',1,0,0,{'updates':['messages']}),nodo('¿Cómo está?',L+'agent',1.7,220,0,{}),nodo('Modelo',L+'lmChatOpenAi',1.2,220,220,{}),
 nodo('¿Está molesto?',B+'if',2.2,560,0,{}),nodo('Avisar al equipo',B+'telegram',1.2,800,-110,{'chatId':'1','text':'x'}),nodo('Seguir igual',B+'noOp',1,800,110,{})],
 connections={**cad('Contesta el cliente','¿Cómo está?','¿Está molesto?'),'¿Está molesto?':{'main':[[{'node':'Avisar al equipo','type':'main','index':0}],[{'node':'Seguir igual','type':'main','index':0}]]},'Modelo':{'ai_languageModel':[[{'node':'¿Cómo está?','type':'ai_languageModel','index':0}]]}},active=False,settings={},pinData={})
hoja=dict(name='Hoja de producción',nodes=[
 nodo('Cada noche a las 23:00',B+'scheduleTrigger',1.2,0,0,{'rule':{'interval':[{'triggerAtHour':23}]}}),nodo('Pedidos de mañana',B+'postgres',2.6,240,0,{'operation':'select'}),
 nodo('Montar la hoja',B+'code',2,480,0,{'jsCode':'return items;'}),nodo('Enviar al obrador',B+'whatsApp',1,720,0,WAP)],
 connections=cad('Cada noche a las 23:00','Pedidos de mañana','Montar la hoja','Enviar al obrador'),active=False,settings={},pinData={})
