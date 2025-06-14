You can see the props that get populated into this table at [Proplists/usermsgprop](Proplists/usermsgprop).
1. Definition
```sql
CREATE TABLE usermsgproplist (
    propid  SMALLINT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    name    VARCHAR(255) DEFAULT NULL,
    des     VARCHAR(255) DEFAULT NULL,

    UNIQUE KEY (name)
)
```