"""
Laboratorio de seguridad informática: portal.py
Integrantes: 
- Jairo Rosas 
-Fernando Alfaro 
- Edgar Loyola
-Arturo Venegas

"""

import tempfile, secrets, json, threading, urllib.request, urllib.error
from pathlib import Path
from portal import Portal, Handler, ThreadingHTTPServer
with tempfile.TemporaryDirectory() as d:
    password=secrets.token_urlsafe(24)
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler); server.portal=Portal(password,Path(d)/'test.sqlite')
    threading.Thread(target=server.serve_forever,daemon=True).start()
    def post(path,data,token=''):
        req=urllib.request.Request(f'http://127.0.0.1:{server.server_port}'+path,json.dumps(data).encode(),{'Content-Type':'application/json','Authorization':'Bearer '+token})
        try: response=urllib.request.urlopen(req)
        except urllib.error.HTTPError as e: response=e
        with response: return response.status,json.load(response)
    def check(name,result,expected):
        status,body=result; assert status==expected,(name,status,body)
        print(f'{name}: HTTP {status} | {body["evento"]} | esperado {expected} | OK')
    login=post('/login',{'usuario':'alumno','password':password}); check('Inicio válido',login,200); token=login[1]['token']
    check('Consulta válida',post('/calificaciones',{'matricula':'123456'},token),200)
    check('Inyección SQL',post('/calificaciones',{'matricula':"' OR '1'='1"},token),400)
    check('Dato malformado',post('/calificaciones',{'matricula':'ABC123'},token),400)
    check('Sin token',post('/calificaciones',{'matricula':'123456'}),401)
    check('Otra matrícula',post('/calificaciones',{'matricula':'654321'},token),403)
    for i in range(5): check(f'Fuerza bruta intento {i+1}',post('/login',{'usuario':'alumno','password':secrets.token_urlsafe(16)}),401)
    check('Fuerza bruta bloqueada',post('/login',{'usuario':'alumno','password':password}),429)
    server.shutdown(); server.server_close()
