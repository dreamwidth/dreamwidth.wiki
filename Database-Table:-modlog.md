1. Definition
```sql
CREATE TABLE modlog (
    journalid  INT UNSIGNED NOT NULL,
    modid      MEDIUMINT UNSIGNED NOT NULL,
    PRIMARY KEY (journalid, modid),
    posterid   INT UNSIGNED NOT NULL,
    subject    CHAR(30),
    logtime    DATETIME,

    KEY (journalid, logtime)
)
```