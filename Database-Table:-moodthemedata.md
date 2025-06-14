1. Definition
```sql
CREATE TABLE moodthemedata (
    moodthemeid int(10) unsigned NOT NULL default '0',
    moodid int(10) unsigned NOT NULL default '0',
    picurl varchar(200) default NULL,
    width tinyint(3) unsigned NOT NULL default '0',
    height tinyint(3) unsigned NOT NULL default '0',

    KEY (moodthemeid),
    PRIMARY KEY  (moodthemeid,moodid)
)
```