[description::This table supports a content-flagging feature that is not enabled in DreamWidth.](description::This table supports a content-flagging feature that is not enabled in DreamWidth.)
Removed in [bug 599](http://bugs.dwscoalition.org/show_bug.cgi?id=599)
1. Definition
```sql
CREATE TABLE content_flag (
  flagid INT UNSIGNED NOT NULL AUTO_INCREMENT,
  journalid INT UNSIGNED NOT NULL,
  typeid TINYINT UNSIGNED NOT NULL,
  itemid INT UNSIGNED,
  catid TINYINT UNSIGNED NOT NULL,
  reporterid INT UNSIGNED NOT NULL,
  reporteruniq VARCHAR(15),
  instime INT UNSIGNED NOT NULL,
  modtime INT UNSIGNED NOT NULL,
  status CHAR(1),

  PRIMARY KEY (flagid),
  INDEX (journalid, typeid, itemid),
  INDEX (instime),
  INDEX (reporterid),
  INDEX (status)
)
```