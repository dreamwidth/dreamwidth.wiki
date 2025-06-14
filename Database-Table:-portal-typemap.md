1. Definition
```sql
CREATE TABLE portal_typemap (
id SMALLINT UNSIGNED AUTO_INCREMENT NOT NULL,
class_name VARCHAR(255),
PRIMARY KEY (id),
UNIQUE (class_name)
)
```