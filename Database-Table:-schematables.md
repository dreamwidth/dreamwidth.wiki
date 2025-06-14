1. Definition
```sql
CREATE TABLE schematables (
    tablename varchar(40) NOT NULL default '',
    public_browsable enum('0','1') NOT NULL default '0',
    redist_mode enum('off','insert','replace') NOT NULL default 'off',
    des text,

    PRIMARY KEY  (tablename)
)
```