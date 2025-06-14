1. Definition
```sql
CREATE TABLE `schools` (
  `schoolid` int(10) unsigned NOT NULL default '0',
  `name` varchar(200) BINARY NOT NULL default *,
  `country` varchar(4) NOT NULL default *,
  `state` varchar(100) BINARY default NULL,
  `city` varchar(100) BINARY NOT NULL default '',
  `url` varchar(255) default NULL,
  PRIMARY KEY  (`schoolid`),
  UNIQUE KEY `country` (`country`,`state`,`city`,`name`)
)
```