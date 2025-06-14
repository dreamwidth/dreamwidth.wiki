1. Definition
```sql
CREATE TABLE schemacols (
    tablename varchar(40) NOT NULL default *,
    colname varchar(40) NOT NULL default *,
    des varchar(255) default NULL,

    PRIMARY KEY  (tablename,colname)
)
```