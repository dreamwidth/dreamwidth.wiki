Clustered. [Description::Stores the actual userpic blobs. Optionally a blob server can be used instead of storing them here in the database.](Description::Stores the actual userpic blobs. Optionally a blob server can be used instead of storing them here in the database.)

Where non-mogile sites store userpics.
1. Definition
```sql
CREATE TABLE userpicblob2 (
    userid int unsigned not null,
    picid int unsigned not null,
    imagedata blob,

    PRIMARY KEY (userid, picid)
) max_rows=10000000
```