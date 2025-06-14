1. Definition
```sql
CREATE TABLE logtext2 (
    journalid INT UNSIGNED NOT NULL,
    jitemid MEDIUMINT UNSIGNED NOT NULL,
    subject VARCHAR(255) DEFAULT NULL,
    event MEDIUMTEXT,

    PRIMARY KEY (journalid, jitemid)
) max_rows=100000000
```