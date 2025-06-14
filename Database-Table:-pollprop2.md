1. Definition
```sql
CREATE TABLE pollprop2 (
    journalid INT UNSIGNED NOT NULL,
    pollid INT UNSIGNED NOT NULL,
    propid SMALLINT UNSIGNED NOT NULL,
    propval VARCHAR(255) NOT NULL,

    PRIMARY KEY (journalid,pollid,propid)
)
```