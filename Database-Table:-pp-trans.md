1. Definition
```sql
CREATE TABLE pp_trans (
    ppid int unsigned not null,
    cartid int unsigned not null,

    transactionid varchar(19),
    transactiontype varchar(15),
    paymenttype varchar(7),
    ordertime int unsigned,
    amt decimal(10,2),
    currencycode varchar(3),
    feeamt decimal(10,2),
    settleamt decimal(10,2),
    taxamt decimal(10,2),
    paymentstatus varchar(20),
    pendingreason varchar(20),
    reasoncode varchar(20),
    ack varchar(20),
    timestamp int unsigned,
    build varchar(20),

    index (ppid),
    index (cartid)
)
```