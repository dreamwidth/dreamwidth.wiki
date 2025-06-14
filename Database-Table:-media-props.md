1. Definition
```sql
CREATE TABLE `media_props` (
  `userid` int(10) unsigned NOT NULL,
  `mediaid` int(10) unsigned NOT NULL,
  `propid` tinyint(3) unsigned NOT NULL,
  `value` MEDIUMBLOB NOT NULL,
  PRIMARY KEY (`userid`, `mediaid`, `propid`)
)
```