[Description::This table is populated at login.](Description::This table is populated at login.)
1. Definition
```sql
CREATE TABLE clientusage (
    userid int(10) unsigned NOT NULL default '0',
    clientid smallint(5) unsigned NOT NULL default '0',
    lastlogin datetime NOT NULL default '0000-00-00 00:00:00',

    PRIMARY KEY  (clientid,userid),
    UNIQUE KEY userid (userid,clientid)
)
```