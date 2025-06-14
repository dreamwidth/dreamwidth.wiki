1. Definition
```sql
CREATE TABLE pp_log (
    ppid int unsigned not null,
    ip varchar(15) not null,
    transtime int unsigned not null,
    req_content text not null,
    res_content text not null,

    index (ppid)
)
```