1. Definition
```sql
CREATE TABLE cc_log (
    cartid int unsigned not null,
    ip varchar(15),
    transtime int unsigned not null,
    req_content text not null,
    res_content text not null,

    index (cartid)
)
```