1. Definition
```sql
CREATE TABLE cc_trans (
    cctransid int unsigned not null auto_increment,
    cartid int unsigned not null,

    gctaskref varchar(255),
    dispatchtime int unsigned,
    jobstate varchar(255),
    joberr varchar(255),

    response char(1),
    responsetext varchar(255),
    authcode varchar(255),
    transactionid varchar(255),
    avsresponse char(1),
    cvvresponse char(1),
    responsecode mediumint unsigned,

    ccnumhash varchar(32) not null,
    expmon tinyint not null,
    expyear smallint not null,
    firstname varchar(25) not null,
    lastname varchar(25) not null,
    street1 varchar(100) not null,
    street2 varchar(100),
    city varchar(40) not null,
    state varchar(40) not null,
    country char(2) not null,
    zip varchar(20) not null,
    phone varchar(40),
    ipaddr varchar(15) not null,

    primary key (cctransid),
    index (cartid)
)
```