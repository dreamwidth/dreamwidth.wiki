1. Definition
```sql
CREATE TABLE `user_schools` (
  `userid` int(10) unsigned NOT NULL default '0',
  `schoolid` int(10) unsigned NOT NULL default '0',
  `year_start` smallint(5) unsigned default NULL,
  `year_end` smallint(5) unsigned default NULL,
  PRIMARY KEY  (`userid`,`schoolid`)
)
```