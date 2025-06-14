1. Definition
```sql
CREATE TABLE moods (
    moodid int(10) unsigned NOT NULL auto_increment,
    mood varchar(40) default NULL,
    parentmood int(10) unsigned NOT NULL default '0',
    weight tinyint unsigned default NULL,

    PRIMARY KEY  (moodid),
    UNIQUE KEY mood (mood)
)
```