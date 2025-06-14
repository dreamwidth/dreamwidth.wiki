1. Definition
```sql
CREATE TABLE s2styles (
    styleid INT UNSIGNED NOT NULL AUTO_INCREMENT,
    PRIMARY KEY (styleid),
    userid  INT UNSIGNED NOT NULL,
    name    VARCHAR(255),
    modtime INT UNSIGNED NOT NULL,

    INDEX (userid)
)
```