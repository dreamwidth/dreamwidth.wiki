1. Definition
```sql
CREATE TABLE pollitem2 (
    journalid INT UNSIGNED NOT NULL,
    pollid INT UNSIGNED NOT NULL,
    pollqid TINYINT UNSIGNED NOT NULL,
    pollitid TINYINT UNSIGNED NOT NULL,
    sortorder TINYINT UNSIGNED NOT NULL DEFAULT '0',
    item VARCHAR(255) DEFAULT NULL,

    PRIMARY KEY  (journalid,pollid,pollqid,pollitid)
)
```