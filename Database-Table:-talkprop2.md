1. Definition
```sql
CREATE TABLE talkprop2 (
    journalid INT UNSIGNED NOT NULL,
    jtalkid INT UNSIGNED NOT NULL,
    tpropid TINYINT UNSIGNED NOT NULL,
    value VARCHAR(255) DEFAULT NULL,

    PRIMARY KEY  (journalid,jtalkid,tpropid)
)
```