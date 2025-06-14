[Description::This table associated userIDs to interests.](Description::This table associated userIDs to interests.) See also [comminterests](Database Table: comminterests)
1. Definition
```sql
CREATE TABLE userinterests (
    userid int(10) unsigned NOT NULL default '0',
    intid int(10) unsigned NOT NULL default '0',

    PRIMARY KEY  (userid,intid),
    KEY (intid)
)
```