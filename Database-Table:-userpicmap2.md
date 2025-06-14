**Deprecated:** Moving over to the [userpicmap3](Database Table: userpicmap3) table.
1. Definition
```sql
CREATE TABLE userpicmap2 (
    userid int(10) unsigned NOT NULL default '0',
    kwid int(10) unsigned NOT NULL default '0',
    picid int(10) unsigned NOT NULL default '0',

    PRIMARY KEY  (userid, kwid)
)
```