[Description::This table stores numbers and message data for text messaging. NOT specific to the TextLJ feature, which is not supported in DreamWidth.](Description::This table stores numbers and message data for text messaging. NOT specific to the TextLJ feature, which is not supported in DreamWidth.)
1. Definition
```sql
CREATE TABLE txtmsg (
    userid int(10) unsigned NOT NULL default '0',
    provider varchar(25) default NULL,
    number varchar(60) default NULL,
    security enum('all','reg','friends') NOT NULL default 'all',

    PRIMARY KEY  (userid)
)
```