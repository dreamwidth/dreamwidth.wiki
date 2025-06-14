You can see the props that get populated into this table at [Proplists/userprop](Proplists/userprop).
1. Definition
```sql
CREATE TABLE userproplist (
    upropid smallint(5) unsigned NOT NULL auto_increment,
    name varchar(50) default NULL,
    indexed enum('1','0') NOT NULL default '1',
    prettyname varchar(60) default NULL,
    datatype enum('char','num','bool') NOT NULL default 'char',
    des varchar(255) default NULL,

    PRIMARY KEY  (upropid),
    UNIQUE KEY name (name)
)
```