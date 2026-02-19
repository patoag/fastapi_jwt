# FastAPI JWT

Backend REST API con FastAPI, autenticación JWT y gestión de usuarios.

## Stack

- **FastAPI** (async)
- **PostgreSQL** + **SQLAlchemy 2.0** (async)
- **Alembic** para migraciones
- **Docker** + **docker-compose**

## Inicio rápido

```bash
# Copiar variables de entorno
cp .env.example .env

# Levantar con Docker
docker-compose up -d

# Ejecutar migraciones
docker-compose exec api alembic upgrade head

# Ver docs
open http://localhost:8000/docs
```

## Endpoints

### Auth (`/api/auth`)

| Método | Ruta       | Descripción                           | Auth |
|--------|------------|---------------------------------------|------|
| POST   | /register  | Registro de nuevo usuario             | No   |
| POST   | /login     | Login, retorna access + refresh token | No   |
| POST   | /refresh   | Renueva access token con refresh      | No   |

### Users (`/api/users`)

| Método | Ruta         | Descripción                    | Auth |
|--------|--------------|--------------------------------|------|
| GET    | /me          | Perfil del usuario autenticado | Sí   |
| PATCH  | /me          | Actualizar perfil propio       | Sí   |
| PUT    | /me/password | Cambiar contraseña             | Sí   |

## Tests

```bash
docker-compose exec api pytest -v
```

## Estructura

```
app/
├── main.py          # App FastAPI, routers, lifespan
├── config.py        # Settings con pydantic-settings
├── database.py      # Engine async, session factory
├── models/          # Modelos SQLAlchemy
├── schemas/         # Schemas Pydantic
├── api/             # Dependencias y rutas
├── services/        # Lógica de negocio
└── core/            # Security (JWT + hashing)
```
