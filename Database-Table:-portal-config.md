1. Definition
```sql
CREATE TABLE portal_config (
userid INT(10),
pboxid SMALLINT,
col CHAR(1),
sortorder TINYINT,
type INT,
PRIMARY KEY(userid,pboxid)
)
```