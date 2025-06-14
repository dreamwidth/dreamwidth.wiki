1. Layout

This layout will print out the base HTML of core2, with a blank stylesheet function.

<syntaxhighlight lang="s2">layerinfo "type" = "layout";

1. put the layout's name here
layerinfo "name" = "";

1. put your username here
layerinfo "author_name" = "";

1. makes it so others can preview your layout and see its source
layerinfo "is_public"       = 1;
layerinfo "source_viewable" = 1;

1. add propgroups: presentation, colors, fonts, images, modules, customcss, text
1. Tabula Rasa source is a good example: http://www.dreamwidth.org/customize/advanced/layersource?id=551

1. this is the function that prints out the stylesheet of the layout
function Page::print_default_stylesheet() {

}</syntaxhighlight>

  1. Themes

If you want to override an existing layout's CSS using a theme layer:

<syntaxhighlight lang="s2">layerinfo "type" = "theme";

1. put the theme's name here
layerinfo "name" = "";

1. put your username here
layerinfo "author_name" = "";

1. makes it so others can preview your theme and see its source
layerinfo "is_public"       = 1;
layerinfo "source_viewable" = 1;

1. this is the function that prints out theme specific CSS
function Page::function print_theme_stylesheet() {

}</syntaxhighlight>

If you want to redo a theme's CSS entirely from scratch:

<syntaxhighlight lang="s2">layerinfo "type" = "theme";

1. put the theme's name here
layerinfo "name" = "";

1. put your username here
layerinfo "author_name" = "";

1. makes it so others can preview your theme and see its source
layerinfo "is_public"       = 1;
layerinfo "source_viewable" = 1;

1. this overrides the layout's stylesheet CSS
function Page::print_default_stylesheet() {

}</syntaxhighlight>

If you are just creating a plan theme for your layout, use this:

<syntaxhighlight lang="s2">layerinfo "type" = "theme";

1. put the theme's name here
layerinfo "name" = "";

1. put your username here
layerinfo "author_name" = "";

1. makes it so others can preview your theme and see its source
layerinfo "is_public"       = 1;
layerinfo "source_viewable" = 1;
</syntaxhighlight>