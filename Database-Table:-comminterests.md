[Description::This table links community-type users to interests.](Description::This table links community-type users to interests.)
1. Definition
```sql
CREATE TABLE comminterests (
    userid int(10) unsigned NOT NULL default '0',
    intid int(10) unsigned NOT NULL default '0',

    PRIMARY KEY  (userid,intid),
    KEY (intid)
)
```