You can see the props that get populated into this table at [Proplists/talkprop](Proplists/talkprop).
1. Definition
```sql
CREATE TABLE talkproplist (
    tpropid smallint(5) unsigned NOT NULL auto_increment,
    name varchar(50) default NULL,
    prettyname varchar(60) default NULL,
    datatype enum('char','num','bool') NOT NULL default 'char',
    scope enum('general', 'local') NOT NULL default 'general',
    ownership ENUM('system', 'user') NOT NULL default 'user',
    des varchar(255) default NULL,

    PRIMARY KEY  (tpropid),
    UNIQUE KEY name (name)
)
```