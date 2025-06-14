1. Definition
```sql
CREATE TABLE logprop2 (
    journalid  INT UNSIGNED NOT NULL,
    jitemid MEDIUMINT UNSIGNED NOT NULL,
    propid TINYINT unsigned NOT NULL,
    value VARCHAR(255) default NULL,

    PRIMARY KEY (journalid,jitemid,propid)
)
```