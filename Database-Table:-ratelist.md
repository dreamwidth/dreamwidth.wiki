1. Definition
```sql
CREATE TABLE ratelist (
    rlid TINYINT UNSIGNED NOT NULL AUTO_INCREMENT,
    name  varchar(50) not null,
    des varchar(255) not null,

    PRIMARY KEY (rlid),
    UNIQUE KEY (name)
)
```