1. Definition
```sql
CREATE TABLE underage (
    uniq        CHAR(15) NOT NULL,
    timeof      INT(10) NOT NULL,

    PRIMARY KEY (uniq),
    KEY         (timeof)
)
```