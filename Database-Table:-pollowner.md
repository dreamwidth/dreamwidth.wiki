1. Definition
```sql
CREATE TABLE pollowner (
    pollid    INT UNSIGNED NOT NULL PRIMARY KEY,
    journalid INT UNSIGNED NOT NULL,

    INDEX (journalid)
)
```