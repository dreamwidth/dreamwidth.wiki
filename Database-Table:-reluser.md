Global. [Description::Stores information about permissions for users to post to journals other than their own, such as community memberships, mod privileges and bans. Most of the edges are stored here, since edges can cross clusters.](Description::Stores information about permissions for users to post to journals other than their own, such as community memberships, mod privileges and bans. Most of the edges are stored here, since edges can cross clusters.)  stores related information in the clustered database.

1. Definition
```sql
CREATE TABLE reluser (
    userid     INT UNSIGNED NOT NULL,
    targetid   INT UNSIGNED NOT NULL,
    type       char(1) NOT NULL,
    PRIMARY KEY (userid,type,targetid),
    KEY (targetid,type)
)
```
Possible values of the <tt>type</tt> field are:

- 'A' means <tt>targetid</tt> can administrate <tt>userid</tt> as a community maintainer
- 'B' means <tt>targetid</tt> is banned in <tt>userid</tt>
- 'P' means <tt>targetid</tt> can post to <tt>userid</tt>
- 'M' means <tt>targetid</tt> can moderate the community <tt>userid</tt>
- 'N' means <tt>targetid</tt> is preapproved to post to community <tt>userid</tt> without moderation
- 'I' means <tt>targetid</tt> invited <tt>userid</tt> to the site