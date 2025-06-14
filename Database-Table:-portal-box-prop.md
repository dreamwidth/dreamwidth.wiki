1. Definition
```sql
CREATE TABLE portal_box_prop (
userid INT(10),
pboxid SMALLINT,
ppropid SMALLINT,
propvalue VARCHAR(255) BINARY,
PRIMARY KEY(userid, pboxid, ppropid)
)
```