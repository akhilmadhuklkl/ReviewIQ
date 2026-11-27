# Database migrations

After installing backend requirements, create and apply migrations with:

```bash
alembic revision --autogenerate -m "initial schema"
alembic upgrade head
```

Never edit production tables manually. Review generated migrations before applying them.

