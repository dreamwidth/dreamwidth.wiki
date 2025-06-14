1. Definition
```sql
CREATE TABLE log2 (
    journalid INT UNSIGNED NOT NULL default '0',
    jitemid MEDIUMINT UNSIGNED NOT NULL,
    PRIMARY KEY  (journalid, jitemid),
    posterid int(10) unsigned NOT NULL default '0',
    eventtime datetime default NULL,
    logtime datetime default NULL,
    compressed char(1) NOT NULL default 'N',
    anum TINYINT UNSIGNED NOT NULL,
    security enum('public','private','usemask') NOT NULL default 'public',
    allowmask bigint(20) unsigned NOT NULL default '0',
    replycount smallint(5) unsigned default NULL,
    year smallint(6) NOT NULL default '0',
    month tinyint(4) NOT NULL default '0',
    day tinyint(4) NOT NULL default '0',
    rlogtime int(10) unsigned NOT NULL default '0',
    revttime int(10) unsigned NOT NULL default '0',

    KEY (journalid,year,month,day),
    KEY `rlogtime` (`journalid`,`rlogtime`),
    KEY `revttime` (`journalid`,`revttime`),
    KEY `posterid` (`posterid`,`journalid`)
)
```