1. Definition
```sql
CREATE TABLE supportprop (
    spid int(10) unsigned NOT NULL default '0',
    prop varchar(30) NOT NULL,
    value varchar(255) NOT NULL,

    PRIMARY KEY (spid, prop)
)
```