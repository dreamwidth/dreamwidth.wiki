This is a CSS tutorial for those who are just starting out with [S2 CSS](S2 CSS) and need a primer.

  1. What is CSS?

CSS (Cascading Style Sheets) are used to provide visual styling to web content.  The idea is that a webpage is marked up in HTML that describes what the content *is*, while CSS describes what the content *looks like*.  This means that you can provide a single webpage with exactly the same HTML code and, if it's marked up properly, different people can experience it in different ways by applying different stylesheets to it.

An example:

Your HTML code says

  &lt;h1&gt;Welcome to my journal&lt;/h1&gt;

Your CSS says:

  h1 { color: #ff0000; }

Result: the heading "Welcome to my journal" will be displayed in red.

CSS can be used to specify any of:

- foreground and background colours
- fonts, sizes, etc
- positioning on the screen
- spacing between lines and characters
- borders, underlines
- spacing, margins
- ... and more

These can be applied to any element on the page, either by HTML tag (as in the h1 example above) or by class of element (many elements with the same role, eg. &lt;div class="entry"&gt; which is used for each entry on a DW journal page), or by the id of a single specific element.

The "cascading" in Cascading Style Sheets refers to the nested relationship between HTML elements.  All viewable parts of the page are nested within the &lt;body&gt; element, and so on down through layout sections, paragraphs, right through to the very smallest elements.  When you apply a CSS style to any element on the page, that styling "cascades" down through any children, allowing you to write the minimum amount of CSS necessary to style the whole page.

  1. Learning CSS

The official source of CSS documentation is the W3C.  Check out the [CSS 2.0 Specification](http://www.w3.org/TR/CSS2/).

  1. CSS tools

The following tools are recommended to help you explore and understand the CSS on any webpage.

    1. Firefox plugins

- [CSSViewer](https://addons.mozilla.org/en-US/firefox/addon/2104)
- [Firebug](http://getfirebug.com/)
- [Web Developer](https://addons.mozilla.org/en-US/firefox/addon/60)