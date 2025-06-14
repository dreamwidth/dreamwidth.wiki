1. Definition
```sql
CREATE TABLE logkwsum (
    journalid INT UNSIGNED NOT NULL,
    kwid      INT UNSIGNED NOT NULL,
    security  BIGINT UNSIGNED NOT NULL,
    entryct   INT UNSIGNED NOT NULL DEFAULT 0,

    PRIMARY KEY (journalid, kwid, security),
    KEY (journalid, security)
)
```