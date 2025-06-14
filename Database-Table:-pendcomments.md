1. Definition
```sql
CREATE TABLE pendcomments (
    jid int(10) unsigned NOT NULL,
    pendcid int(10) unsigned NOT NULL,
    data blob NOT NULL,
    datesubmit int(10) unsigned NOT NULL,

    PRIMARY KEY (pendcid, jid),
    KEY (datesubmit)
)
```