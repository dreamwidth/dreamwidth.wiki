The following ids are high-level wrappers for sections of the page. They are useful for things you want to apply to the whole page, and for spatial layout purposes.

  1. Main page sections

All of the below IDs are attached to &lt;div&gt;s and have <tt>div.inner</tt>s nested inside of them.

    1. <tt>#canvas</tt>

- **Affects:** The whole page, excluding the nav strip.  The body tag will have <tt>.has-navstrip</tt> or <tt>.no-navstrip</tt> to indicate whether the page is displaying the nav strip.
- **Views:** All.
- **Other information:** Wherever possible, this should be used instead of <tt>body</tt> to do things like changing the font for your whole journal. Contains <tt>#header</tt>, <tt>#content</tt> and <tt>#footer</tt>.

      1. <tt>#header</tt>

- **Affects:** The page header, containing the title/subtitle of the page.
- **Views:** All
- **Other information:** This would usually contain an h1 and h2 saying something like "Your Name / Recent Entries".

The header on each page contains three title header ids:

- **<tt>h1#title</tt>** -- title of the journal
- **<tt>h2#subtitle</tt>** -- subtitle of the journal
- **<tt>h2#pagetitle</tt>** -- title of the page

      1. <tt>#content</tt>

- **Affects:** Contains the <tt>#primary</tt>, <tt>#secondary</tt>, and <tt>#tertiary</tt> divs
- **Views:** All
- **Other information:**

        1. <tt>#primary</tt>

- **Affects:** Main content area (user entries on Recent, other users' entries on Read, calendar on Calendar)
- **Views:** All
- **Other information:** <tt>#primary</tt>, <tt>#secondary</tt>, and <tt>#tertiary</tt> are layout identifiers.  CSS for these areas will generally be focused on size and positioning rather than the formatting of their contents.

        1. <tt>#secondary</tt>

- **Affects:** A sidebar or other non-primary section of the page, usually used to for modules such as navigation, links, calendar, tags etc
- **Views:** All
- **Other information:** <tt>#primary</tt>, <tt>#secondary</tt>, and <tt>#tertiary</tt> are layout identifiers.  CSS for these areas will generally be focused on size and positioning rather than the formatting of their contents.

        1. <tt>#tertiary</tt>

- **Affects:** Additional sidebar or similar.  In a three-column layout, this would be the second sidebar, but it could also appear at the bottom of the page, or anywhere else where you might want to put modules.
- **Views:** All
- **Other information:** <tt>#primary</tt>, <tt>#secondary</tt>, and <tt>#tertiary</tt> are layout identifiers.  CSS for these areas will generally be focused on size and positioning rather than the formatting of their contents.

      1. <tt>#footer</tt>

- **Affects:** Footer, at the bottom of the page.
- **Views:** All.
- **Other information:** Note: there is a footer <i>class</i> that's used inside entries, but this is the footer at the bottom of the page.

The footer can contain modules.

  1. Body classes

The &lt;body&gt; tag is classed in several ways.

    1. Page Type

The body will have a class indicating what page type you're viewing.

- **<tt>.page-day</tt>**: For the Day Page view
- **<tt>.page-entry</tt>**: For the Entry Page view
- **<tt>.page-recent</tt>**: For the Recent Page view
- **<tt>.page-month</tt>**: For the Month Page view
- **<tt>.page-archive</tt>**: For the Year Page view
- **<tt>.page-read</tt>**: For the Read Page view
- **<tt>.page-network</tt>**: For the Network Page view
- **<tt>.page-tags</tt>**: For the Tags view

    1. Layout Type

Another class will indicate what layout type has been set:

- **<tt>.one-column</tt>**: for designs that don't use sidebars
- **<tt>.two-columns</tt>**: for any two column design
- **<tt>.three-columns</tt>**: for any three column design
- **<tt>.column-left</tt>**: for any design with a sidebar on the left
- **<tt>.column-right</tt>**: for any design with a sidebar on the right
- **<tt>.two-columns-left</tt>**: for two column designs that put the sidebar on the left
- **<tt>.two-columns-right</tt>**: for two column designs that put the sidebar on the right
- **<tt>.three-columns-sides</tt>**: for three column designs that put each sidebar on the sides
- **<tt>.three-columns-left</tt>**: for three column designs that put both sidebars on the left
- **<tt>.three-columns-right</tt>**: for three column designs that put both sidebars on the right

You don't have to design for all of these, but this gives you the capability to.

    1. Logged Status

These indicates whether the viewer is logged in.

- **<tt>.logged-in</tt>**
- **<tt>.logged-out</tt>**

    1. Subscription and Access Type

These indicate what the viewer's circle status is in relation to the journal they are viewing.

- **<tt>.my-journal</tt>**: On the viewer's own journal
- **<tt>.subscribed</tt>**: For a journal the viewer has subscribed to
- **<tt>.not-subscribed</tt>**: For a journal the viewer doesn't subscribed to, and logged-out users
- **<tt>.has-access</tt>**: For a journal the viewer has reading or posting access to
- **<tt>.no-access</tt>**: For a journal the viewer doesn't have reading or posting access to, and logged-out users

    1. Membership Type

These indicates what the viewer's membership status is when they are viewing community journals.

- **<tt>.is-admin</tt>**: For maintainers
- **<tt>.is-moderator</tt>**: For moderators (and maintainers since they always have moderation capabilities)
- **<tt>.is-member</tt>**: For members
- **<tt>.non-member</tt>**: For non members and logged-out users

    1. Navstrip

There is also a class to indicate whether the navigation strip is being displayed or not:

- <b><tt>.has-navstrip</tt></b>: This page has the navstrip on.
- <b><tt>.no-navstrip</tt></b>: This page does not have the navstrip on.