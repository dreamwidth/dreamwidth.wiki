Modules are meant to provide styles with flexible methods of rearranging ancillary content and providing features to styles like page summaries, link lists, tag lists, layout credits, and calendar summaries.  Users can rearrange the order and showing of modules in the wizard customize area instead of editing the style.

1. Containing classes

Modules can be found in the following page sections:

- <tt>div.#secondary&gt;div.inner</tt>
- <tt>div.#tertiary&gt;div.inner</tt>

  1. <tt>div.module-wrapper</tt>

Inside the <tt>div.inner</tt> class.

    1. <tt>div.module-section-one</tt> or <tt>div.module-section-two</tt>

Within this there are specific classes for different modules:

- <tt>div.module-photo</tt>
- <tt>div.module-user-links</tt>
- <tt>div.module-about</tt>
- <tt>div.module-navlinks</tt>
- <tt>div.module-calendar</tt>
- <tt>div.module-syndicate</tt>
- <tt>div.module-pagesummary</tt>
- <tt>div.module-time</tt>
- <tt>div.module-powered</tt>
- <tt>div.module-userprofile</tt>
- <tt>div.module-tags_list</tt>
- <tt>div.module-pagesummary</tt>
- <tt>div.module-search</tt>

      1. <tt>h2.module-header</tt>

Not all modules have this.

- **Affects:** Titles of module sections such as Tags, Page Summary, Syndicate, etc.
- **Other information:** *<tt>h2.module-header a</tt>* refers to those items that are links instead of pure text.

      1. <tt>.module-content</tt>

This affects the content of modules such as tags list, links list, free text, about section, page summary. *<tt>.module-content a</tt>* refers to  those items that are links instead of pure text.

1. Specific modules

  1. Lists

These modules contain lists:

- <tt>.module-navlinks</tt> -- contains navigation links
- <tt>.module-tags_list</tt> -- contains the list of tags
- <tt>.module-pagesummary</tt> -- summary of posts/comments on the page
- <tt>.module-typelist</tt> -- a list of links

    1. <tt>ul.module-list</tt>

      1. <tt>li.module-list-item</tt>

  1. <tt>.module-calendar</tt>

Inside its <tt>.module-content</tt>, there is a table with:

- <tt>td.empty-day</tt> -- a day that didn't have any posts and thus has nothing in it.
- <tt>td.entry-day</tt> -- a day that has posts; this means there will be a linked number inside the post.

If the calendar is displayed horizontally, there is no table but you can use similar classes:

- <tt>.empty-day</tt>
- <tt>.entry-day</tt>

  1. <tt>.module-time</tt>

Inside its <tt>.module-content</tt>:

- <tt>span#load-time</tt> -- contains the time the page was loaded.

  1. <tt>.module-powered</tt>

- <tt>span#site-branding</tt> -- contains "Powered by [Dreamwidth Studios](http://www.dreamwidth.org/)"

  1. <tt>.module-tags_list</tt>

After the <tt>ul.module-list</tt>, there might be this:

- <tt>div.manage-tags-link</tt> -- contains a link to the manage tags page, if the viewer can has the appropriate permissions.

Also note that the list items here have [tag visibility classes](http://wiki.dwscoalition.org/notes/S2_CSS:_Tag_page_ids_and_classes#Visibility_classes).

  1. <tt>.module-search</tt>

Contains <tt>div.search-form</tt>, inside is the form.

<tt>.search-box</tt> is the text entry.
<tt>.search-button</tt> is the submit button.

  1. No header modules

These modules have no headers:

- <tt>.module-navlinks</tt> -- but some styles have added one.
- <tt>.module-time</tt>
- <tt>.module-powered</tt>