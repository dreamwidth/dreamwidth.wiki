This table is used by the [ljbackup](ljbackup.pl) and [ljumover](ljumover.pl) daemons to track the transitions of users between clusters.
1. Definition
```sql
CREATE TABLE clustermove_inprogress (
    userid      INT UNSIGNED NOT NULL,
    locktime    INT UNSIGNED NOT NULL,
    dstclust    SMALLINT UNSIGNED NOT NULL,
    moverhost   INT UNSIGNED NOT NULL,
    moverport   SMALLINT UNSIGNED NOT NULL,
    moverinstance CHAR(22) NOT NULL, # base64ed MD5 hash

    PRIMARY KEY (userid)
)
```
moverinstance identifies an instance of the [ljumover](ljumover.pl) daemon.