1. Definition
```sql
CREATE TABLE faqcat (
    faqcat varchar(20) NOT NULL default '',
    faqcatname varchar(100) default NULL,
    catorder int(11) default '50',

    PRIMARY KEY  (faqcat)
)
```