## Seguridad
Cristóbal Ulloa

## Herramienta de IA utilizada
Claude


## Prompt
> "Estoy trabajando en una aplicación en el entorno de Django, actualmente el sistema cuenta con una capa mínima de seguridad, contando con autenticación mediante Login y log out. Qué herramientas, integraciones o recomendaciones de seguridad son óptimos para fortalecer la seguridad del sistema." 

## Sugerencias propuestas por Claude:
1. **Throttling:** limitar los intentos de peticiones al a API para evitar ataques de fuerza bruta.
2. **SimpleJWT:** Integración de un token con ciclo de vida y expiración.
3. **SECRET_KEY:** mover la clave con que Django firma sesiones y tokens CSRF desde `settings.py` a un archivo `.env` con `python-dotenv`, para que no quede pública en GitHub.


## Implementación: Throttling

Para la implementación del Throttling para limitar los intentos de inicio de sesión se realizaron 2 pasos esenciales: integrar la configuración del módulo DEFAULT_THROTTLE_RATES en [settings.py](evaluacion4/settings.py) y en[views.py](alumnos_app/views.py) se importaron los decoradores y las clases.

![Implementación de Throttling, 10 intentos por minuto](captura.png)


### Motivo
El motivo de implementación se fundamenta en las recomendaciones por parte de la OWASP TOP 10 y OWASP API Security Top, referenciado por las siguientes categorías:

- A07:2025: Authentication Failures
- API2: 2023: Broken Authentication

Estas categorías recomiendan limitar los intentos de inicio de sesión para prevenir ataques de fuerza bruta.

El endpoint de '/login' es el único accesible públicamente, cualquier persona o bot podría vulnerar el servidor enviando miles de peticiones por minuto, afectando la integridad del sistema entero.

Con esta integración, la vista de 'login' fue fortalecido con Throttling, configurado para permitir 10 intentos por minuto, retornando un código **HTTP_429_TOO_MANY_REQUESTS** y bloqueando cualquier otra petición adicional a esa vista.