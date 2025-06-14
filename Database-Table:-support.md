1. Definition
```sql
CREATE TABLE support (
    spid int(10) unsigned NOT NULL auto_increment,
    reqtype enum('user','email') default NULL,
    requserid int(10) unsigned NOT NULL default '0',
    reqname varchar(50) default NULL,
    reqemail varchar(70) default NULL,
    state enum('open','closed') default NULL,
    authcode varchar(15) NOT NULL default '',
    spcatid int(10) unsigned NOT NULL default '0',
    subject varchar(80) default NULL,
    timecreate int(10) unsigned default NULL,
    timetouched int(10) unsigned default NULL,
    timemodified int(10) unsigned default NULL,
    timeclosed int(10) unsigned default NULL,

    PRIMARY KEY  (spid),
    INDEX (state),
    INDEX (requserid),
    INDEX (reqemail)
)
```