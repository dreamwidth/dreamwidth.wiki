[Description::This table stores metadata of poll properties used.](Description::This table stores metadata of poll properties used.)

You can see the props that get populated into this table at [Proplists/pollprop](Proplists/pollprop).
1. Definition
```sql
CREATE TABLE pollproplist2 (
    propid SMALLINT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) DEFAULT NULL,
    des VARCHAR(255) DEFAULT NULL,
    scope ENUM('general', 'local') DEFAULT 'general' NOT NULL,

    UNIQUE KEY (name)
)
```