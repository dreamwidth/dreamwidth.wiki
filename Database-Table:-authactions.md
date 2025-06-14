1. Definition
```sql
CREATE TABLE authactions (
    aaid int(10) unsigned NOT NULL auto_increment,
    userid int(10) unsigned NOT NULL default '0',
    datecreate datetime NOT NULL default '0000-00-00 00:00:00',
    authcode varchar(20) default NULL,
    action varchar(50) default NULL,
    arg1 varchar(255) default NULL,

    PRIMARY KEY  (aaid)
)
```