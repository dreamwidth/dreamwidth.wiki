In addition to the entry stuff described in [S2 CSS: Entry ids and classes](S2 CSS: Entry ids and classes), these additional classes are found only on the entry page.  They mostly apply to the display of comments.

The entry page has <tt>body.page-entry</tt> as its body class.

1. Changes from normal entry classes

The bottom is a bit different from that described in [S2 CSS: Entry ids and classes](S2 CSS: Entry ids and classes):

  1. <tt>div.footer</tt>

    1. <tt>div.tag</tt>

    1. <tt>ul.entry-management-links</tt>

    1. <tt>hr.above-entry-interaction-links</tt>

    1. <tt>ul.entry-interaction-links</tt>

    1. <tt>hr.below-entry-interaction-links</tt>

    1. <tt>hr.below-reply-container</tt>

1. <tt>div#comments</tt>

has <tt>div.inner</tt>

- **Affects:** The whole comments section of the page.  This is right under the <tt>div.entry-wrapper</tt>.

  1. <tt>div.comment-thread</tt>

- <tt>.comment-depth-odd</tt> -- An odd level comment in the thread.  Threads start at odd.
- <tt>.comment-depth-even</tt> -- An even level comment in the thread.  Threads start at even.
- <tt>.comment-depth-$N</tt> -- Where $N is the level depth of the comment.

  1. <tt>div#cmt$N</tt> =
=
$N stands for the number of the comments.  This isn't really all that useful for styling, it's more of a marker for browsers to be able to link to a certain comment.

Has inline style of:

 style='margin-left: 25px; margin-top: 5px'

      1. <tt>div.comment-wrapper</tt>

Different classes:

- <tt>.comment-wrapper-odd</tt> -- An odd numbered comment for comments on that level in the thread.
- <tt>.comment-wrapper-even</tt> -- An even numbered comment for comments on that level in the thread.
- <tt>.visible</tt> -- This comment is visible.
- <tt>.deleted</tt> -- This comment is deleted.
- <tt>.screened</tt> -- This comment is screened.
- <tt>.poster-$USER </tt> -- This comment was made by $USER
- <tt>.full</tt>
- <tt>.partial</tt>
- <tt>.no-userpic</tt> -- This comment doesn't have an icon.
- <tt>.has-userpic</tt> -- This comment has an icon.
- <tt>.entry-author</tt> -- This comment was made by the entry's author.

        1. <tt>div.separator</tt>, with <tt>div.separator-before</tt> and <tt>div.separator-after</tt>

These separator divs come before and after comment content.

These divs have an <tt>.inner</tt> div, too.

        1. <tt>div.comment</tt>

    1. <tt>div.bottomcomment</tt>

      1. <tt>ul.entry-management-links</tt>

      1. <tt>ul.entry-interaction-links</tt>

1. Inside <tt>div.comment</tt>

has <tt>.inner</tt>

  1. <tt>div.header</tt>

    1. <tt>div.comment-title</tt>

    1. <tt>span.datetime</tt>

  1. <tt>div.contents</tt>

has <tt>.inner</tt>

    1. <tt>div.userpic</tt>

    1. <tt>span.poster</tt> and <tt>span.comment-poster</tt>

      1. <tt>span.ljuser</tt>

    1. <tt>span.poster-ip</tt>

Only shown to viewers.

    1. <tt>div.comment-content</tt>

  1. <tt>div.footer</tt>

has <tt>.inner</tt>

    1. <tt>span.multiform-checkbox</tt>

    1. <tt>ul.comment-management-links</tt>

The links/buttons for managing comments: delete/screen/freeze/track/etc

- <tt>li.link</tt>
- <tt>li.delete_comment</tt>
- <tt>li.screen_comment</tt>
- <tt>li.freeze_thread</tt>
- <tt>li.watch_thread</tt>

    1. <tt>ul.comment-interaction-links</tt>

The text links to reply/parent/thread on a given topic

- <tt>li.link</tt>
- <tt>li.reply</tt>
- <tt>li.thread</tt>