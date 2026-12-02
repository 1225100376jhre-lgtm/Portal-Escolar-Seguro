# Portal Escolar Seguro UTNG

## Información del proyecto

- Universidad Tecnológica del Norte de Guanajuato (UTNG).
- Asignatura: Programación de Redes.
- Unidad 5: Implementación de mecanismos de seguridad.
- Equipo 1.

## Descripción

Proyecto académico orientado a la implementación de mecanismos de seguridad en aplicaciones Python y redes mediante Cisco Packet Tracer. Se utiliza un escenario ficticio de un portal escolar institucional.

## Objetivo

Proteger el acceso a la información escolar mediante autenticación, autorización, validación de entradas, segmentación de red y control del tráfico.

## Tecnologías utilizadas

- Python 3.10 o superior.
- SQLite.
- Cisco Packet Tracer.
- VLAN y ACL extendidas.
- HTTPS.
- Git y GitHub.

## Mecanismos de seguridad implementados

- Autenticación de usuarios mediante credenciales.
- Autorización mediante tokens.
- Validación de datos de entrada.
- Protección contra inyección SQL.
- Bloqueo temporal ante intentos de fuerza bruta.
- Restricción de consultas de matrículas no autorizadas.
- Registro de eventos en una bitácora.
- Segmentación de red mediante VLAN.
- Filtrado de tráfico mediante ACL.
- Acceso al portal mediante HTTPS y bloqueo de HTTP.

## Estructura del repositorio

- Codigo/: aplicación Python y pruebas automatizadas.
- Red/: simulación de Cisco Packet Tracer.
- Evidencias/: capturas de configuración y funcionamiento.
- Autoevaluacion/: autoevaluaciones de los integrantes.
- .gitignore: exclusión de archivos locales y sensibles.

## Ejecución de las pruebas automatizadas

Desde la carpeta principal del proyecto, ejecutar:

```bash
python Codigo/pruebas.py
```

Las pruebas verifican el inicio de sesión, consultas autorizadas, entradas inválidas, inyección SQL, ausencia de token, acceso no autorizado y bloqueo por fuerza bruta.

## Ejecución manual de la aplicación

En CMD de Windows, ejecutar:

```cmd
cd Codigo
set /p PORTAL_PASSWORD=Contrasena de laboratorio: 
python portal.py
```

Introducir una contraseña propia de laboratorio cuando sea solicitada.

La API estará disponible localmente en http://127.0.0.1:8000.

Endpoints:

- POST /login: autenticación del usuario.
- POST /calificaciones: consulta autorizada mediante token Bearer.

## Simulación de red

Abrir el archivo Red/Portal.pkt en Cisco Packet Tracer.

| VLAN | Segmento | Red |
|---|---|---|
| 10 | Alumnos | 10.10.0.0/20 |
| 20 | Docentes | 10.20.0.0/24 |
| 30 | Administración | 10.30.0.0/24 |
| 40 | Portal escolar | 10.40.0.0/24 |
| 50 | Servidor de datos | 10.50.0.0/24 |

El portal escolar está disponible en https://10.40.0.10 dentro de la simulación.

Los alumnos, docentes y administradores pueden acceder al portal mediante HTTPS. El servidor de datos tiene restricciones de acceso y únicamente Administración tiene permitido realizar pruebas ICMP hacia él.

## Resultados

Las pruebas realizadas demostraron el funcionamiento de los mecanismos de seguridad evaluados, permitiendo las comunicaciones autorizadas y bloqueando las solicitudes no permitidas.

## Consideraciones de seguridad

El proyecto tiene fines exclusivamente académicos. La API Python funciona localmente mediante HTTP, mientras que HTTPS se demuestra en Cisco Packet Tracer. No se deben utilizar datos personales reales ni publicar contraseñas, tokens, bases de datos o bitácoras sensibles.

## Equipo 1 - UTNG
