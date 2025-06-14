1. Definition
```sql
CREATE TABLE notifytypelist (
    ntypeid   SMALLINT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    class     VARCHAR(100),

    UNIQUE (class)
)
```