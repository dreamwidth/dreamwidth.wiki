1. Definition
```sql
CREATE TABLE pollresult2 (
    journalid INT UNSIGNED NOT NULL,
    pollid INT UNSIGNED NOT NULL,
    pollqid TINYINT UNSIGNED NOT NULL,
    userid INT UNSIGNED NOT NULL,
    value VARCHAR(1024) DEFAULT NULL,

    PRIMARY KEY  (journalid,pollid,pollqid),
    KEY (userid,pollid)
)
```