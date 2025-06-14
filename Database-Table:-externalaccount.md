1. Definition
```sql
CREATE table externalaccount (
    userid int unsigned NOT NULL,
    acctid int unsigned NOT NULL,
    username varchar(64) NOT NULL,
    password varchar(64),
    siteid int unsigned,
    servicename varchar(128),
    servicetype varchar(32),
    serviceurl varchar(128),
    xpostbydefault enum('1','0') NOT NULL default '0',
    recordlink enum('1','0') NOT NULL default '0',
    active enum('1', '0') NOT NULL default '1',
    options blob,
    primary key (userid, acctid),
    index (userid)
)
```