1. Definition
```sql
CREATE TABLE openid_external (
    userid int(10) unsigned NOT NULL default '0',
    url varchar(255) binary default NULL,

    KEY userid (userid)
)
```