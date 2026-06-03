## `body.page-tags`
- **Affects:** The entire tag page
- **Views:** On the tag page
- **Other information**

## `ul.ljtaglist`
This is inside the `div#primary`&gt;`div.inner` section.

- **Affects:** The unordered list of tags on the tag page
- **Views:** On the tag page
- **Other information**

## Visibility classes
These classes are applied to the `li` of the tags and refer to the tag's visibility to viewers:

- `.visibility-public`
- `.visibility-protected`
- `.visibility-group`
- `.visibility-private`

Note that tags somebody doesn't have access to won't appear.  That is, a logged out viewer won't see `.visibility-protected` tags, for instance.  However, this does allow people to style tags based on their visibility, letting a viewer know what visibility a tag is at.  These classes also appear in the [tags list module](./S2-CSS:-Module-ids-and-classes#module-tags-list).
