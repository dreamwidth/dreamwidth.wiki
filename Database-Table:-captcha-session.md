1. Definition
```sql
CREATE TABLE captcha_session (
    sess char(20) NOT NULL default '',
    sesstime int(10) unsigned NOT NULL default '0',
    lastcapid int(11) default NULL,
    trynum smallint(6) default '0',

    PRIMARY KEY  (`sess`),
    KEY sesstime (`sesstime`)
)
```