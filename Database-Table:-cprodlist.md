[Description::This table supports the prodding feature not currently supported in Dreamwidth.](Description::This table supports the prodding feature not currently supported in Dreamwidth.)
1. Definition
```sql
CREATE TABLE cprodlist (
    cprodid   SMALLINT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    class     VARCHAR(100),

    UNIQUE (class)
)
```