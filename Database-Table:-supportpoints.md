1. Definition
```sql
CREATE TABLE supportpoints (
    spid int(10) unsigned NOT NULL default '0',
    userid int(10) unsigned NOT NULL default '0',
    points tinyint(3) unsigned default NULL,

    KEY (spid),
    KEY (userid)
)
```