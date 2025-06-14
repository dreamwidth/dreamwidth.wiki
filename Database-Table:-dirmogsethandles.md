1. Definition
```sql
CREATE TABLE dirmogsethandles (
    conskey  char(40) PRIMARY KEY,
    exptime  INT UNSIGNED NOT NULL,

    INDEX    (exptime)
)
```