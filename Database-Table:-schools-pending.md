1. Definition
```sql
CREATE TABLE schools_pending (
  `pendid` int(10) unsigned NOT NULL auto_increment,
  `userid` int(10) unsigned NOT NULL default '0',
  `name` varchar(255) NOT NULL default *,
  `country` varchar(4) NOT NULL default *,
  `state` varchar(255) default NULL,
  `city` varchar(255) NOT NULL default '',
  `url` varchar(255) default NULL,
  PRIMARY KEY (`pendid`),
  KEY `userid` (`userid`)
)
```