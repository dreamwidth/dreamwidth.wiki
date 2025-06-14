[Description::This table stores information about interests.](Description::This table stores information about interests.) For associations to users, see [userinterests](Database Table: userinterests).
1. Definition
```sql
CREATE TABLE interests (
    intid int(10) unsigned NOT NULL,
    intcount mediumint(8) unsigned default NULL,

    PRIMARY KEY  (intid)
)
```