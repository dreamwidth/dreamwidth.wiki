1. Definition
```sql
CREATE TABLE sysban (
    banid     MEDIUMINT UNSIGNED NOT NULL AUTO_INCREMENT,
    PRIMARY KEY (banid),
    status    ENUM('active','expired') NOT NULL DEFAULT 'active',
    INDEX     (status),
    bandate   DATETIME,
    banuntil  DATETIME,
    what      VARCHAR(20) NOT NULL,
    value     VARCHAR(80),
    note      VARCHAR(255)
)
```