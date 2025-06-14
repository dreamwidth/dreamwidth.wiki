1. Definition
```sql
CREATE TABLE `logslugs` (
  `journalid` int(10) unsigned NOT NULL DEFAULT '0',
  `jitemid` mediumint(8) unsigned NOT NULL,
  `slug` varchar(255) NOT NULL,
  PRIMARY KEY (`journalid`,`jitemid`),
  UNIQUE KEY `journalid` (`journalid`,`slug`)
)
```