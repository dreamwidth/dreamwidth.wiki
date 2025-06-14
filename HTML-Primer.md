The following primer tries to give a short overview of HTML.  See also the [CSS Primer](CSS Primer) and [Browser Developing Tools](Browser Developing Tools).

1. Basic formatting: Tags and attributes

An HTML tag is surrounded by `&lt; &gt;` brackets.  Most tags come as a set with an "opening" form (Example: `&lt;div&gt;`) and a "closing" form with a / (Example: `&lt;/div&gt;`)  A few tags are self-closing and can either be written with a closing slash (Examples: `&lt;/br /&gt;`, `&lt;hr /&gt;`, `&lt;img /&gt;`) or not (`&lt;br&gt;`, `&lt;hr&gt;`, `&lt;img&gt;`) An individual tag inside of an HTML document is called an "element".

HTML tags nest together much like nesting boxes: tags can contain other tags inside of them between the opening and closing forms of the tag.  Self-closing tags can't contain other tags.

Tags can also have attributes, which come in the form of `name="value"`.  For instance, when you are making a link to another page using the `&lt;a&gt;` tag, your code will be:

<syntaxhighlight lang="html4strict">
<a href="http://www.dreamwidth.org">Dreamwidth</a>
</syntaxhighlight>

In this instance, the href part of the opening tag is an attribute.  The text inside of the link tag is what shows up as the link, and then the tag closes with the `&lt;/a&gt;` form of the tag.

Some important tag attributes are classes and ids.  A class is a label that one can place on a tag, and an id is a unique identifier.  You can then use these class and ID tags to apply CSS rules to an element-- see the [CSS Primer](CSS Primer) for more information.

  1. Inline versus block elements

- [Block vs inline elements](http://webdesign.about.com/od/htmltags/qt/block_vs_inline_elements.htm)

1. Tag Overview

  1. Html, Head and Body; comments

The basic structure of an HTML page uses these tags.

- `&lt;html&gt;` -- The HTML tag contains everything else.
- `&lt;head&gt;` -- The head tag doesn't contain tags that show up on the page.  Instead, it includes other resource files, the title of the page, and other [metadata tags](http://www.w3schools.com/html5/tag_meta.asp).
- `&lt;body&gt;` -- The body tag contains all of the tags that actually show up on the page.

Example of the HTML, head, and body tags put together in their proper order:

<syntaxhighlight lang="html4strict">
<html>
<head><title>My Page</title></head>
<body>
<p>Content of my page</p>
</body>
</html>
</syntaxhighlight>

Notice that inside the head tag, we are using a title tag, and inside the body we are using a paragraph tag.

  1. Head tags

- <code><title></code> -- To define the window title of your page.
- <code><link></code> -- To link to other resources such as CSS stylesheets or scripts.

  1. Divs

Div tags mostly exist to give structure to an HTML page--they don't do anything on their own as they're just containers and are usually used with class or ID attributes.  They are block elements.

  1. Spans

A span tag is mostly used to contain inline elements--again, usually used with class or ID attributes as they don't do anything on their own.  Span tags are inline elements.

  1. Paragraphs and Break tags

- `&lt;p&gt;` -- This tag defines a paragraph in the text. This is a preformated tag. Text within a paragraph has some space before and after it.
- `&lt;br /&gt;` -- This tag introduces a line break.
- `&lt;hr /&gt;` -- This tag introduces a 1px thick horizontal line.

  1. Links

The link tag is the `&lt;a&gt;` tag:

<syntaxhighlight lang="html4strict">
<a href="http://www.dreamwidth.org">Dreamwidth</a>
</syntaxhighlight>

  1. Images

The image tag is how to include an image in an HTML document.  For instance, here is an image to Dreamwidth's little username icon:

<syntaxhighlight lang="html4strict">
<img src="http://s.dreamwidth.org/img/silk/identity/user.png" width="16" height="16" />
</syntaxhighlight>

  1. Headings

Headings are block level elements meant to organize a page into sections (think of entries in a table of contents)--the smaller the number, the higher the heading is in the hierarchy. Headings are preformated tags: text within a heading has a certain size, some spacing before and after it and is bold.

- `&lt;h1&gt;` -- the highest level, usually the biggest in size
- `&lt;h2&gt;`
- `&lt;h3&gt;`
- `&lt;h4&gt;`
- `&lt;h5&gt;`
- `&lt;h6&gt;`

  1. Lists

There are a few different types of lists.

    1. Unordered and ordered lists

- `&lt;ol&gt;` -- This tag surrounds list elements in ordered lists.
- `&lt;ul&gt;` -- This tag surrounds list elements in unordered lists.
- `&lt;li&gt;` -- This is the tag for an individual list element in both ordered and unordered lists

    1. Definition list

Not used too commonly:

- `&lt;dl&gt;` -- The tag that contains all of the list elements
- `&lt;dt&gt;` -- The title part of the definition in the list
- `&lt;dd&gt;` -- The definition part of the definition in the list.

  1. Tables

- `&lt;table&gt;` -- Goes around the entire table
- `&lt;caption&gt;` -- Gives the table a caption
- `&lt;thead&gt;` -- This optionally goes around rows in the head of the table
- `&lt;tbody&gt;` -- This optionally goes around rows in the body of the table
- `&lt;tr&gt;` -- Indicates a row
- `&lt;th&gt;` -- Table cell that is a header
- `&lt;td&gt;` -- Normal table cell

  1. Quoting

- `&lt;blockquote&gt;` -- use for longer, block quotes
- `&lt;q&gt;` -- use for shorter, inline quotes

1. References

- [HTML5](http://www.w3schools.com/html5/html5_reference.asp) reference -- shows what's new and deprecated