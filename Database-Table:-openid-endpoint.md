1. Definition
```sql
CREATE TABLE openid_endpoint (
    endpoint_id int(10) unsigned NOT NULL auto_increment,
    url varchar(255) BINARY NOT NULL default '',
    last_assert_time int(10) unsigned default NULL,

    PRIMARY KEY  (endpoint_id),
    UNIQUE KEY url (url),
    KEY last_assert_time (last_assert_time)
)
```