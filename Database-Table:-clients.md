This table is populated at startup with all distinct values of .
1. Definition
```sql
CREATE TABLE clients (
    clientid smallint(5) unsigned NOT NULL auto_increment,
    client varchar(40) default NULL,

    PRIMARY KEY  (clientid),
    KEY (client)
)
```