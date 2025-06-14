1. Definition
```sql
CREATE TABLE gco_map (
    gcoid bigint unsigned not null,
    cartid int unsigned not null,

    email varchar(255),
    contactname varchar(255),

    index (gcoid),
    unique (cartid)
)
```