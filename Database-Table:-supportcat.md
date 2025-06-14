1. Definition
```sql
CREATE TABLE supportcat (
    spcatid int(10) unsigned NOT NULL auto_increment,
    catname varchar(80) default NULL,
    sortorder mediumint(8) unsigned NOT NULL default '0',
    basepoints tinyint(3) unsigned NOT NULL default '1',

    PRIMARY KEY  (spcatid)
)
```