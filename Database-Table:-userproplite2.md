[Description::This table is used to store multihomed userprops on the clustered database.](Description::This table is used to store multihomed userprops on the clustered database.) It represents the same dataset as , but blank values are saved as empty strings in , and discarded from .
1. Definition
```sql
CREATE TABLE userproplite2 (
    userid int(10) unsigned NOT NULL default '0',
    upropid smallint(5) unsigned NOT NULL default '0',
    value varchar(255) default NULL,

    PRIMARY KEY  (userid,upropid),
    KEY (upropid)
)
```