1. Definition
```sql
CREATE TABLE embedcontent_preview (
    userid      int(10) unsigned NOT NULL default '0',
    moduleid    int(10) NOT NULL default '0',
    content     text,
    linktext    VARCHAR(255),
    url         VARCHAR(255),

    PRIMARY KEY  (userid,moduleid)
) ENGINE=InnoDB
```