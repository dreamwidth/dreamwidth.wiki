1. Definition
```sql
CREATE TABLE email (
    userid    INT UNSIGNED NOT NULL PRIMARY KEY,
    email     VARCHAR(50),

    INDEX     (email)
)
```