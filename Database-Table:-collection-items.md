1. Definition
```sql
CREATE TABLE `collection_items` (
  `userid` int(10) unsigned NOT NULL,
  `colitemid` int(10) unsigned NOT NULL,
  `colid` int(10) unsigned NOT NULL,
  `itemtype` tinyint(3) unsigned NOT NULL,
  `itemownerid` int(10) unsigned NOT NULL,
  `itemid` int(10) unsigned NOT NULL,
  `logtime` int(10) unsigned NOT NULL,
  PRIMARY KEY (`userid`,`colid`,`colitemid`),
  UNIQUE (`userid`,`colid`,`itemtype`,`itemownerid`,`itemid`),
  INDEX (`itemtype`,`itemownerid`,`itemid`)
)
```