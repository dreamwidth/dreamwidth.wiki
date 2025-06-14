1. Definition
```sql
CREATE TABLE usermsg (
    journalid    INT UNSIGNED NOT NULL,
    msgid        INT UNSIGNED NOT NULL,
    type         ENUM('in','out') NOT NULL,
    parent_msgid INT UNSIGNED,
    otherid      INT UNSIGNED NOT NULL,
    timesent     INT UNSIGNED,
    state        CHAR(1) default 'A',

    PRIMARY KEY  (journalid,msgid),
    INDEX (journalid,type,otherid),
    INDEX (journalid,timesent)
)
```