1. Definition
```sql
CREATE TABLE supportnotify (
    spcatid int(10) unsigned NOT NULL default '0',
    userid int(10) unsigned NOT NULL default '0',
    level enum('all','new') default NULL,

    KEY (spcatid),
    KEY (userid),
    PRIMARY KEY  (spcatid,userid)
)
```