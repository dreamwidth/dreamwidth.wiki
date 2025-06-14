1. Definition
```sql
CREATE TABLE `media_versions` (
  `userid` int(10) unsigned NOT NULL,
  `mediaid` int(10) unsigned NOT NULL,
  `versionid` int(10) unsigned NOT NULL,
  `width` smallint(5) unsigned NOT NULL,
  `height` smallint(5) unsigned NOT NULL,
  `filesize` int(10) unsigned NOT NULL,
  PRIMARY KEY (`userid`,`mediaid`,`versionid`)
)
```