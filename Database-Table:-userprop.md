1. Definition
```sql
CREATE TABLE userprop (
    userid int(10) unsigned NOT NULL default '0',
    upropid smallint(5) unsigned NOT NULL default '0',
    value varchar(60) default NULL,

    PRIMARY KEY  (userid,upropid),
    KEY (upropid,value)
)
```