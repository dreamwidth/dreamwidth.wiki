1. Definition
```sql
CREATE TABLE subsproplist (
    subpropid  SMALLINT UNSIGNED NOT NULL AUTO_INCREMENT,
    name       VARCHAR(255) DEFAULT NULL,

    PRIMARY KEY (subpropid),
    UNIQUE KEY (name)
)
```