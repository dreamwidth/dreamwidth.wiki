1. Definition
```sql
CREATE TABLE blockwatch_events (
    id int unsigned NOT NULL auto_increment,
    name varchar(255) NOT NULL,

    PRIMARY KEY (id),
    UNIQUE KEY (name)
)
```