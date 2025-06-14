1. Definition
```sql
CREATE TABLE `collections` (
  `userid` int(10) unsigned NOT NULL,
  `colid` int(10) unsigned NOT NULL,
  `paruserid` int(10) unsigned NOT NULL,
  `parcolid` int(10) unsigned NOT NULL,
  `anum` tinyint(3) unsigned NOT NULL,
  `state` char(1) NOT NULL DEFAULT 'A',
  `security` enum('public','private','usemask') NOT NULL DEFAULT 'public',
  `allowmask` bigint(20) unsigned NOT NULL DEFAULT '0',
  `logtime` int(10) unsigned NOT NULL,
  PRIMARY KEY (`userid`,`colid`),
  INDEX (`paruserid`,`parcolid`)
)
```