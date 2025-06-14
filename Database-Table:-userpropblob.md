1. Definition
```sql
CREATE TABLE userpropblob (
    userid INT(10) unsigned NOT NULL default '0',
    upropid SMALLINT(5) unsigned NOT NULL default '0',
    value blob,

    PRIMARY KEY (userid,upropid)
)
```