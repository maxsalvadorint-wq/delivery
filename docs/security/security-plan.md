# Seguridad

## MVP

- Hash de contraseñas con Argon2.
- JWT para autenticación.
- Roles `client`, `restaurant` y `admin`.
- Variables sensibles en `.env`.
- CORS restringido a frontend local.

## Próximas mejoras

- Refresh tokens.
- Rate limiting con Redis.
- HTTPS detrás de Nginx.
- Auditoría de acciones administrativas.
- Validación estricta de permisos por recurso.
