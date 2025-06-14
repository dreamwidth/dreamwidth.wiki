1. Definition
```sql
CREATE TABLE tempanonips (
    reporttime  INT(10) UNSIGNED NOT NULL,
    ip          VARCHAR(15) NOT NULL,
    journalid   INT(10) UNSIGNED NOT NULL,
    jtalkid     INT(10) UNSIGNED NOT NULL,

    PRIMARY KEY (journalid, jtalkid),
    INDEX       (reporttime)
)
```