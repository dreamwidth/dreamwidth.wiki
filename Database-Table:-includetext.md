1. Definition
```sql
CREATE TABLE includetext (
    incname  VARCHAR(80) NOT NULL PRIMARY KEY,
    inctext  TEXT,
    updatetime   INT UNSIGNED NOT NULL,

    INDEX (updatetime)
)
```