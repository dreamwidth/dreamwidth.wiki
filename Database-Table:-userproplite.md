[description::Associates users to properties at the global level.](description::Associates users to properties at the global level.) See also [userproplite2](Database Table: userproplite2)
1. Definition
```sql
CREATE TABLE userproplite (
    userid int(10) unsigned NOT NULL default '0',
    upropid smallint(5) unsigned NOT NULL default '0',
    value varchar(255) default NULL,

    PRIMARY KEY  (userid,upropid),
    KEY (upropid)
)
```