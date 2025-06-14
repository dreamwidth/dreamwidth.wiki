1. Definition
```sql
CREATE TABLE statkeylist (
    statkeyid  int unsigned NOT NULL auto_increment,
    name       varchar(255) default NULL,

    PRIMARY KEY (statkeyid),
    UNIQUE KEY (name)
)
```