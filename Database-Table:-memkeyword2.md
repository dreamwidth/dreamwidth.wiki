1. Definition
```sql
CREATE TABLE memkeyword2 (
    userid      INT(10) UNSIGNED NOT NULL DEFAULT '0',
    memid       INT(10) UNSIGNED NOT NULL DEFAULT '0',
    kwid        INT(10) UNSIGNED NOT NULL DEFAULT '0',

    PRIMARY KEY (userid, memid, kwid),
    KEY         (userid, kwid)
)
```