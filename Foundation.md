Foundation is a responsive front-end network.  We are going to convert our current site skins to use Foundation and [SCSS](SCSS).  Advantages:

- All pages can be designed to work with both mobile and desktop pages, using the same HTML.
- We can start to use the advantages of [SCSS](SCSS), such as variables and mixins.

  1. Skeleton .tt page using Foundation

<source lang="text">
[%# path/to/file.tt

Short description of the page

Authors:
    name <name@email.com>

Copyright (c) <years> by Dreamwidth Studios, LLC

This program is free software; you may redistribute it and/or modify it under
the same terms as Perl itself.  For a copy of the license, please reference
'perldoc perlartistic' or 'perldoc perlgpl'.
%]

[%- sections.title = ".title" | ml -%]
[%- CALL dw.active_resource_group( "foundation" ) -%]

[%- dw.need_res( { group => "foundation" },
                 "<file>" ...) -%]
</source>

Note: the last line is needed only if you're loading CSS or JS files for the page. Otherwise you can leave it out.

  1. Error handling in Foundation pages

See the skeleton for the controller which outlines how to do [Error_Handling](Error_Handling).

  1. Styling Foundation pages

Default styling should work for most pages. If you ever need custom styling, you should refer to the [style guide](http://www.dreamwidth.org/dev/style-guide) and [the corresponding .tt page](https://github.com/dreamwidth/dw-free/blob/develop/views/dev/style-guide.tt).

  1. Documentation

- [Foundation](http://foundation.zurb.com)
- [SASS](http://sass-lang.com/) (which SCSS is a variant of)
- [Template Toolkit / Foundation Conversion Guide](Template Toolkit / Foundation Conversion Guide)