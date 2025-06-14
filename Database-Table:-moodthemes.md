1. Definition
```sql
CREATE TABLE moodthemes (
    moodthemeid int(10) unsigned NOT NULL auto_increment,
    ownerid int(10) unsigned NOT NULL default '0',
    name varchar(50) default NULL,
    des varchar(100) default NULL,
    is_public enum('Y','N') NOT NULL default 'N',

    PRIMARY KEY  (moodthemeid),
    KEY (is_public),
    KEY (ownerid)
)
```