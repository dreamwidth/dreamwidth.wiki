1. Definition
```sql
CREATE TABLE faq (
    faqid mediumint(8) unsigned NOT NULL auto_increment,
    question text,
    answer text,
    sortorder int(11) default NULL,
    faqcat varchar(20) default NULL,
    lastmodtime datetime default NULL,
    lastmoduserid int(10) unsigned NOT NULL default '0',

    PRIMARY KEY  (faqid)
)
```