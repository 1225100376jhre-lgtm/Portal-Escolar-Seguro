"""
Laboratorio de seguridad informática: portal.py
Integrantes: 
- Jairo Rosas 
-Fernando Alfaro 
- Edgar Loyola
-Arturo Venegas

"""


"""API de laboratorio local; no usar en producción."""
import os, re, sqlite3, secrets, hashlib, hmac, time, json, logging
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from contextlib import closing
from threading import Lock
BASE=Path(__file__).parent
DB=BASE/'laboratorio.sqlite'
logging.basicConfig(filename=BASE/'seguridad.log',level=logging.INFO,format='%(asctime)s %(message)s')
class Portal:
    def __init__(self, password, db=DB):
        if not password: raise ValueError('Defina PORTAL_PASSWORD')
        self.db=db; self.salt=secrets.token_bytes(16)
        self.digest=self.hash(password); self.tokens={}; self.failures={}; self.lock=Lock()
        with closing(sqlite3.connect(db)) as c, c:
            c.execute('CREATE TABLE IF NOT EXISTS notas (matricula TEXT, materia TEXT, nota INTEGER)')
            if not c.execute('SELECT COUNT(*) FROM notas').fetchone()[0]:
                c.execute('INSERT INTO notas VALUES (?,?,?)',('123456','Redes',95))
    def hash(self,p): return hashlib.pbkdf2_hmac('sha256',p.encode(),self.salt,200000)
    def result(self,status,event,**data):
        logging.info('estado=%s evento=%s',status,event)
        return status,dict(evento=event,**data)
    def login(self,data):
        # Una cuenta ficticia; bloqueo por cuenta, no por IP.
        with self.lock:
            now=time.monotonic(); count,until=self.failures.get('alumno',(0,0))
            if until>now: return self.result(429,'bloqueo_temporal')
            if until: count=0
            p=data.get('password'); u=data.get('usuario')
            if not isinstance(p,str) or len(p)>256 or u!='alumno' or not hmac.compare_digest(self.hash(p),self.digest):
                count+=1; self.failures['alumno']=(count,now+60 if count>=5 else 0)
                return self.result(401,'credenciales_invalidas')
            self.failures.clear(); token=secrets.token_urlsafe(32); self.tokens[token]=now+900
            return self.result(200,'login_correcto',token=token)
    def grades(self,token,matricula):
        with self.lock:
            if self.tokens.get(token,0)<=time.monotonic(): return self.result(401,'token_invalido')
        if not isinstance(matricula,str) or not re.fullmatch(r'[0-9]{6}',matricula): return self.result(400,'entrada_invalida')
        if matricula!='123456': return self.result(403,'acceso_denegado')
        # Los parámetros nunca se concatenan con SQL.
        with closing(sqlite3.connect(self.db)) as c, c:
            rows=c.execute('SELECT materia, nota FROM notas WHERE matricula=?',(matricula,)).fetchall()
        return self.result(200,'consulta_correcta',notas=rows)
class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=4096: raise ValueError()
            data=json.loads(self.rfile.read(n)); assert isinstance(data,dict)
            if self.path=='/login': status,body=self.server.portal.login(data)
            elif self.path=='/calificaciones': status,body=self.server.portal.grades(self.headers.get('Authorization','').removeprefix('Bearer '),data.get('matricula'))
            else: status,body=404,{'evento':'ruta_inexistente'}
        except (ValueError,AssertionError,UnicodeError): status,body=self.server.portal.result(400,'json_invalido')
        raw=json.dumps(body).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(raw))); self.end_headers(); self.wfile.write(raw)
if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8000),Handler); server.portal=Portal(os.environ.get('PORTAL_PASSWORD')); print('API local: http://127.0.0.1:8000'); server.serve_forever()