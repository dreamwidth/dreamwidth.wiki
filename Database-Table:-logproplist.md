You can see the props that get populated into this table at [Proplists/logprop](Proplists/logprop).
1. Definition
```sql
CREATE TABLE logproplist (
    propid tinyint(3) unsigned NOT NULL auto_increment,
    name varchar(50) default NULL,
    prettyname varchar(60) default NULL,
    sortorder mediumint(8) unsigned default NULL,
    datatype enum('char','num','bool') NOT NULL default 'char',
    scope enum('general', 'local') NOT NULL default 'general',
    ownership ENUM('system', 'user') NOT NULL default 'user',
    des varchar(255) default NULL,

    PRIMARY KEY  (propid),
    UNIQUE KEY name (name)
)
```