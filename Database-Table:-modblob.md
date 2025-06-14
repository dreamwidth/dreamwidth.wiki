1. Definition
```sql
CREATE TABLE modblob (
    journalid  INT UNSIGNED NOT NULL,
    modid      INT UNSIGNED NOT NULL,
    PRIMARY KEY (journalid, modid),
    request_stor    MEDIUMBLOB
)
```