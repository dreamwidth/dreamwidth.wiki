1. Definition
```sql
CREATE TABLE `schools_attended` (
  `schoolid` int(10) unsigned NOT NULL default '0',
  `userid` int(10) unsigned NOT NULL default '0',
  `year_start` smallint(5) unsigned default NULL,
  `year_end` smallint(5) unsigned default NULL,
  PRIMARY KEY  (`schoolid`,`userid`)
)
```