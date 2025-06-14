[description::This table stores some of the permanent, account-specific data for personal accounts, communities and feeds.](description::This table stores some of the permanent, account-specific data for personal accounts, communities and feeds.)

See [Journal types](Journal types) for possible values of journaltype.
1. Definition
```sql
CREATE TABLE user (
    userid int(10) unsigned NOT NULL auto_increment,
    user char(25) default NULL,
    caps SMALLINT UNSIGNED NOT NULL DEFAULT 0,
    email char(50) default NULL,
    password char(30) default NULL,
    status char(1) NOT NULL default 'N',
    statusvis char(1) NOT NULL default 'V',
    statusvisdate datetime default NULL,
    name char(50) default NULL,
    bdate date default NULL,
    themeid int(11) NOT NULL default '1',
    moodthemeid int(10) unsigned NOT NULL default '1',
    opt_forcemoodtheme enum('Y','N') NOT NULL default 'N',
    allow_infoshow char(1) NOT NULL default 'Y',
    allow_contactshow char(1) NOT NULL default 'Y',
    allow_getljnews char(1) NOT NULL default 'N',
    opt_showtalklinks char(1) NOT NULL default 'Y',
    opt_whocanreply enum('all','reg','friends') NOT NULL default 'all',
    opt_gettalkemail char(1) NOT NULL default 'Y',
    opt_htmlemail enum('Y','N') NOT NULL default 'Y',
    opt_mangleemail char(1) NOT NULL default 'N',
    useoverrides char(1) NOT NULL default 'N',
    defaultpicid int(10) unsigned default NULL,
    has_bio enum('Y','N') NOT NULL default 'N',
    txtmsg_status enum('none','on','off') NOT NULL default 'none',
    is_system enum('Y','N') NOT NULL default 'N',
    journaltype char(1) NOT NULL default 'P',
    lang char(2) NOT NULL default 'EN',

    PRIMARY KEY  (userid),
    UNIQUE KEY user (user),
    KEY (email),
    KEY (status),
    KEY (statusvis)
)  PACK_KEYS=1
```