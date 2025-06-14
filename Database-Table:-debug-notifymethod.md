1. Definition
```sql
CREATE TABLE debug_notifymethod (
    userid       int unsigned not null,
    subid        int unsigned,
    ntfytime     int unsigned,
    origntypeid  int unsigned,
    etypeid      int unsigned,
    ejournalid   int unsigned,
    earg1        int,
    earg2        int,
    schjobid     varchar(50) null
)
```