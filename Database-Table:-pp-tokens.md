1. Definition
```sql
CREATE TABLE pp_tokens (
    ppid int unsigned not null auto_increment,
    inittime int unsigned not null,
    touchtime int unsigned not null,
    cartid int unsigned not null,
    status varchar(20) not null,

    token varchar(20) not null,
    email varchar(255),
    firstname varchar(255),
    lastname varchar(255),
    payerid varchar(255),

    primary key (ppid),
    unique (cartid),
    index (token)
)
```