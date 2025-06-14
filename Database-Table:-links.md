1. Definition
```sql
CREATE TABLE links (
    journalid int(10) unsigned NOT NULL default '0',
    ordernum tinyint(4) unsigned NOT NULL default '0',
    parentnum tinyint(4) unsigned NOT NULL default '0',
    url varchar(255) default NULL,
    title varchar(255) NOT NULL default '',
    hover varchar(255) default NULL,

    KEY  (journalid)
)
```