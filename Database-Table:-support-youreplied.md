1. Definition
```sql
CREATE TABLE support_youreplied (
    userid  INT UNSIGNED NOT NULL,
    spid    INT UNSIGNED NOT NULL,

    PRIMARY KEY (userid, spid)
)
```