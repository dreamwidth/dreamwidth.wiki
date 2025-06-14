1. Definition
```sql
CREATE TABLE dbweights (
    dbid    TINYINT UNSIGNED NOT NULL,
    role    VARCHAR(25) NOT NULL,
    PRIMARY KEY (dbid, role),
    norm    TINYINT UNSIGNED NOT NULL,
    curr    TINYINT UNSIGNED NOT NULL
)
```