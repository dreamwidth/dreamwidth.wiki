Classes that represent users are [UserLite](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#class.UserLite) and [User](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#class.UserLite).

  1. Creating a UserLite object from a username

  1. Get the User object of the journal being viewed

  1. Viewer information

All of the below functions return True or False.

    1. Is the viewer logged in

Returns true if the user viewing the page is logged in. It's recommended that your page links to the site login page if the user isn't logged in.

 viewer_logged_in()

    1. Does the viewer subscribe

Returns true if the user viewing the page is logged in and can search that journal.

 viewer_is_subscribed()

    1. Does the viewer have access

Returns true if the user viewing the page is logged in and has access to the journal being viewed. In communities, returns true if the viewer is a member of the community.

 viewer_has_access()

    1. Can the viewer search the journal

Returns true if the user viewing the page is logged in and can search that journal.

 viewer_can_search()

    1. Does the viewer see the control strip

Returns true if reader will see the built in control strip.

 viewer_sees_control_strip()

    1. Is the viewer a member of the community

Returns true if the user viewing the page is both logged in, and is a member of the community being viewed. Always returns false for personal journals, since they cannot have members.

 viewer_is_member()

    1. Is the viewer a maintainer of the community

Returns true if the user viewing a community is logged in and a maintainer of the community.

 viewer_is_moderator()

    1. Is the viewer an administrator of the community

Returns true if the user viewing a community is logged in and is an admin of the community.

 viewer_is_admin()

    1. Does the viewer own the content being viewed

Returns true if the user viewing the page is both logged in, and is the owner of the content in question. Useful for returning links to manage information, or edit entries.

 viewer_is_owner()

    1. Can the viewer manage tags

Returns true if the user viewing the page can add, edit, and delete tags on the journal being viewed.

 viewer_can_manage_tags()