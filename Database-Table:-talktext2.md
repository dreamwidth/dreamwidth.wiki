1. Definition
```sql
CREATE TABLE talktext2 (
    journalid INT UNSIGNED NOT NULL,
    jtalkid INT UNSIGNED NOT NULL,
    subject VARCHAR(100) DEFAULT NULL,
    body TEXT,

    PRIMARY KEY (journalid, jtalkid)
) max_rows=100000000
```