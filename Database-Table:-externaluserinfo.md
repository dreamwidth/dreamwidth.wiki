1. Definition
```sql
CREATE TABLE externaluserinfo (
    site INT UNSIGNED NOT NULL,
    user VARCHAR(50) NOT NULL,
    last INT UNSIGNED,
    type CHAR(1),

    PRIMARY KEY (site, user)
)
```