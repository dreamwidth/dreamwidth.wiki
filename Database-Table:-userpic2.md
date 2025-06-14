1. Definition
```sql
CREATE TABLE userpic2 (
    picid int(10) unsigned NOT NULL,
    userid int(10) unsigned NOT NULL default '0',
    fmt char(1) default NULL,
    width smallint(6) NOT NULL default '0',
    height smallint(6) NOT NULL default '0',
    state char(1) NOT NULL default 'N',
    picdate datetime default NULL,
    md5base64 char(22) NOT NULL default *,
    comment varchar(255) BINARY NOT NULL default *,
    description varchar(255) BINARY NOT NULL default '',
    flags tinyint(1) unsigned NOT NULL default 0,
    location enum('blob','disk','mogile') default NULL,

    PRIMARY KEY  (userid, picid)
)
```