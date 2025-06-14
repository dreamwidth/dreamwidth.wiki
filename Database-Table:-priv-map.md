1. Definition
```sql
CREATE TABLE priv_map (
    prmid mediumint(8) unsigned NOT NULL auto_increment,
    userid int(10) unsigned NOT NULL default '0',
    prlid smallint(5) unsigned NOT NULL default '0',
    arg varchar(40) default NULL,

    PRIMARY KEY  (prmid),
    KEY (userid),
    KEY (prlid)
)
```