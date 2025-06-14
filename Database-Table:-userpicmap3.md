[Description::Stores userpic keyword mappings.](Description::Stores userpic keyword mappings.)

- NULL kwid with non-NULL picid is a pic#xxxx keyword
- NULL picid with non-NULL kwid is a unassigned keyword
- NULL picid and kwid is a redirect.
1. Definition
```sql
CREATE TABLE userpicmap3 (
    userid int(10) unsigned NOT NULL default '0',
    mapid int(10) unsigned NOT NULL,
    kwid int(10) unsigned,
    picid int(10) unsigned,
    redirect_mapid int(10) unsigned,

    PRIMARY KEY (userid, mapid),
    UNIQUE KEY  (userid, kwid),
    INDEX redirect (userid, redirect_mapid)
)
```