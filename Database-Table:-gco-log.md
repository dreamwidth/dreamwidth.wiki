1. Definition
```sql
CREATE TABLE gco_log (
    gcoid bigint unsigned not null,
    ip varchar(15) not null,
    transtime int unsigned not null,
    req_content text not null,

    index (gcoid)
)
```