> 🚧 **Stub —** needs expansion. text=Needs overall description

All color properties are of the form color_[area]_[class] (for example, color_entry_background or color_subject_text).  They are all strings, designed to take color codes.

# Classes
Available classes are:

- <strong>background:</strong> defines the background color
- <strong>bar:</strong> defines the header bar color
- <strong>border:</strong> defines the border color
- <strong>interaction_links:</strong> defines colors used for interaction links
- <strong>link:</strong> defines the link color; subclasses are link_active, link_hover, link_visited
- <strong>text:</strong> defines the color of non-link text
- <strong>title:</strong> defines the color of the title text

# Areas
Available areas:

- <strong>comment</strong> - colors used for comments (but not entries)
  - classes: bar

- <strong>entry</strong> - colors used for entries and comments
  - classes: background, border, interaction_links, link (and all subclasses), text, title

- <strong>module</strong> - colors used for header/footer/sidebar modules
  - classes: background, border, link (and all subclasses), text, title

- <strong>page</strong> - colors used for other elements on the page
  - classes: background, link, text, title
