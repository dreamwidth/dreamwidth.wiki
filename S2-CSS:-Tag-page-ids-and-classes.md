1. <tt>body.page-tags</tt>

- **Affects:** The entire tag page
- **Views:** On the tag page
- **Other information**

  1. <tt>ul.ljtaglist</tt>

This is inside the <tt>div#primary</tt>&gt;<tt>div.inner</tt> section.

- **Affects:** The unordered list of tags on the tag page
- **Views:** On the tag page
- **Other information**

  1. Visibility classes

These classes are applied to the <tt>li</tt> of the tags and refer to the tag's visibility to viewers:

- <tt>.visibility-public</tt>
- <tt>.visibility-protected</tt>
- <tt>.visibility-group</tt>
- <tt>.visibility-private</tt>

Note that tags somebody doesn't have access to won't appear.  That is, a logged out viewer won't see <tt>.visibility-protected</tt> tags, for instance.  However, this does allow people to style tags based on their visibility, letting a viewer know what visibility a tag is at.  These classes also appear in the [tags list module](S2_CSS:_Module_ids_and_classes#.module-tags_list).