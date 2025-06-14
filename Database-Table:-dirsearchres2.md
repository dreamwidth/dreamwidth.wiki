1. Definition
```sql
CREATE TABLE dirsearchres2 (
    qdigest varchar(32) NOT NULL default '',
    dateins datetime NOT NULL default '0000-00-00 00:00:00',
    userids blob,

    PRIMARY KEY  (qdigest),
    KEY (dateins)
)
```