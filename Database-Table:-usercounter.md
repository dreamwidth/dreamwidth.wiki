See also [counter](Database Table: counter)
1. Definition
```sql
CREATE TABLE usercounter (
    journalid  INT UNSIGNED NOT NULL,
    area       CHAR(1) NOT NULL,
    PRIMARY KEY (journalid, area),
    max        INT UNSIGNED NOT NULL
)
```