1. Definition
```sql
CREATE TABLE noderefs (
    nodetype char(1) NOT NULL default '',
    nodeid int(10) unsigned NOT NULL default '0',
    urlmd5 varchar(32) NOT NULL default *,
    url varchar(120) NOT NULL default *,

    PRIMARY KEY  (nodetype,nodeid,urlmd5)
)
```