1. Definition
```sql
CREATE TABLE supportlog (
    splid int(10) unsigned NOT NULL auto_increment,
    spid int(10) unsigned NOT NULL default '0',
    timelogged int(10) unsigned NOT NULL default '0',
    type enum('req','custom','faqref') default NULL,
    faqid mediumint(8) unsigned NOT NULL default '0',
    userid int(10) unsigned NOT NULL default '0',
    message text,

    PRIMARY KEY  (splid),
    KEY (spid)
)
```