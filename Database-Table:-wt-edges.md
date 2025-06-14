1. Definition
```sql
CREATE TABLE wt_edges (
    from_userid int(10) unsigned NOT NULL default '0',
    to_userid int(10) unsigned NOT NULL default '0',
    fgcolor mediumint unsigned NOT NULL default '0',
    bgcolor mediumint unsigned NOT NULL default '16777215',
    groupmask bigint(20) unsigned NOT NULL default '1',
    showbydefault enum('1','0') NOT NULL default '1',

    PRIMARY KEY  (from_userid,to_userid),
    KEY (to_userid)
)
```