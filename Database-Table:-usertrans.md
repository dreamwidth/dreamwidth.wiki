1. Definition
```sql
CREATE TABLE `usertrans` (
    `userid` int(10) unsigned NOT NULL default '0',
    `time` int(10) unsigned NOT NULL default '0',
    `what` varchar(25) NOT NULL default *,
    `before` varchar(25) NOT NULL default *,
    `after` varchar(25) NOT NULL default '',

    KEY `userid` (`userid`),
    KEY `time` (`time`)
)
```