# MVP 2.2 backup and rollback drill

## Pre-migration backup

```bash
docker compose -f docker-compose.staging.yml exec -T postgres \
  pg_dump -U reviewiq -d reviewiq -Fc > reviewiq-staging-before-migration.dump
```

Store the dump in the approved encrypted backup location. Do not commit it to Git.

## Apply migration

```bash
docker compose -f docker-compose.staging.yml exec backend alembic upgrade head
```

Record the migration revision and deployment identifier in the release log.

## Restore drill

1. Create a disposable PostgreSQL database.
2. Restore the dump into the disposable database.
3. Confirm users, repositories, reviews, findings, metrics, organizations, and memberships are present.
4. Apply the migration to the disposable database.
5. Run health, readiness, API, and review smoke tests.

## Rollback

```bash
docker compose -f docker-compose.staging.yml exec backend alembic downgrade 002_review_pipeline_results
```

Only downgrade after the release owner confirms the application version is compatible with the target schema. If downgrade is unsafe, restore the last known-good dump and redeploy the matching application version.

## Acceptance evidence

- Backup timestamp, size, and checksum recorded.
- Restore completed in a disposable database.
- Migration upgrade and downgrade completed successfully.
- Review smoke test passed after restore.
- Recovery time and data-loss window recorded.
