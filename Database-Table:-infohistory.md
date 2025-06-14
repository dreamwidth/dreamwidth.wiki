1. Definition
```sql
CREATE TABLE infohistory (
    userid int(10) unsigned NOT NULL default '0',
    what varchar(15) NOT NULL default '',
    timechange datetime NOT NULL default '0000-00-00 00:00:00',
    oldvalue varchar(255) default NULL,
    other varchar(30) default NULL,

    KEY userid (userid)
)
```