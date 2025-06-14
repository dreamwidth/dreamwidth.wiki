1. Definition
```sql
CREATE TABLE `expunged_users` (
    user varchar(25) NOT NULL default '',
    expunge_time int(10) unsigned NOT NULL default '0',

    PRIMARY KEY  (user),
    KEY expunge_time (expunge_time)
)
```