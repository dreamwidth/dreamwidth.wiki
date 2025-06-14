Making a page with the routing and Template Toolkit system requires a few things:

1. Define a URL string or pattern
1. Create a handler function, attached to the URL string or pattern
1. Make any needed templates

The URL(s) and handler function(s) go into the controller file, which will be somewhere in <tt>$LJHOME/cgi-bin/DW/Controller</tt>.

The template(s) will go into <tt>$LJHOME/views</tt>.

1. Defining a URL

First, you need to define a URL in a controller file in <tt>$LJHOME/cgi-bin/DW/Controller</tt>.  This will tell the system what handler function to use for a given URL pattern.

Here are some examples of registering a URL.  There are two main functions to do this with, <tt>register_string</tt> and <tt>register_regex</tt>.

<syntaxhighlight lang="perl">
1. This registers a static string, which is an application page.
DW::Routing->register_string( '/misc/whereami', \&whereami_handler,
    app => 1 );

1. This registers a regular expression.  Later, we can get the
1. contents inside the parentheticals.  This lets us make "clean" urls
1. like /nav/read and /nav/create that are equivalent to
1. /nav?cat=create
DW::Routing->register_regex( qr!^/nav(?:/([a-z]*))?$!, \&nav_handler,
    app => 1 );

1. This registers a user page, so, for example, it would be accessed at
1. username.dreamwidth.org/data/edges
1. This also explicitly sets our default output format to be JSON.
DW::Routing->register_string( "/data/edges", \&edges_handler,
    user => 1, format => 'json' );</syntaxhighlight>

  1. Defining an index page

<syntaxhighlight lang="perl">
1. This is all you have to do
DW::Routing->register_string( '/something/index', \&index_handler,
    app => 1 );
</syntaxhighlight>

This registers all of /something, /something/ and /something/index

1. Creating a handler function

The handler function tells the system what to do with the browser request it is receiving.  It's also defined in the controller file you register the URL in, in <tt>$LJHOME/cgi-bin/DW/Controller</tt>.  The handler function will look up things, define variables we need for the page, and pass them onto the template.

I'm going to use the Nav controller as an example.  You can see the entire page at [DW::Controller::Nav.pm](https://github.com/dreamwidth/dw-free/blob/develop/cgi-bin/DW/Controller/Nav.pm).

We define our URL in the same file we place the handler function, so we'll start there:

<syntaxhighlight lang="perl">package DW::Controller::Nav;

use strict;
use warnings;
use DW::Controller;
use DW::Routing;
use DW::Template;
use DW::Logic::MenuNav;
use JSON;

1. Defines the URL for routing.  I could use register_string( '/nav' ... ) if I didn't want to capture arguments
1. This is an application page, not a user styled page, and the default format is HTML (ie, /nav gives /nav.html)
DW::Routing->register_regex( qr!^/nav(?:/([a-z]*))?$!, \&nav_handler, app => 1 );</syntaxhighlight>

First, I want to get the options, subpatterns, and request:

<syntaxhighlight lang="perl"># handles menu nav pages
sub nav_handler {
    my ( $opts, $cat ) = @_;
    my $r = DW::Request->get;</syntaxhighlight>

Remember that subpattern I made in my URL regex?  I'll figure out if I'm using it or an argument here.

<syntaxhighlight lang="perl">
    # Check for a category like nav/read, then for a ?cat=read argument, else no category
    $cat ||= $r->get_args->{cat} || '';</syntaxhighlight>

Here, I'm doing error checking.  If I don't get back the array of menu hashes, I'm going to serve an error page that contains a translated error message.  Notice how I have to define the whole path to the error message, and can't just use ".error.invalidcat".

<syntaxhighlight lang="perl">    # this function returns an array reference of menu hashes
    my $menu_nav = DW::Logic::MenuNav->get_menu_display( $cat )
        or return error_ml( '/nav.tt.error.invalidcat' );</syntaxhighlight>

I'm getting some cruft that is needed by the real menu that I don't want to display on this page, so I'll go through all the menus and strip out HTML from the titles.  Ideally there would be a Template Toolkit filter that could do this, but I have not found one yet; we may have to make one.

<syntaxhighlight lang="perl">    # this data doesn't need HTML in the titles, like in the real menu
    for my $menu ( @$menu_nav ) {
        for my $item ( @{ $menu->{items} } ) {
            $item->{text} = LJ::strip_html( $item->{text} );
        }
    }</syntaxhighlight>

This is a nifty part.  I can display the contents of this page either as HTML or as JSON (which is made for machine parsing), with very very little additional code.

The first one is how to return something as JSON. I just print out the object conversion to the request and return OK.

<syntaxhighlight lang="perl">    # display according to the format
    my $format = $opts->format;
    if ( $format eq 'json' ) {
        # this prints out the menu navigation as JSON and returns
        $r->print( JSON::objToJson( $menu_nav ) );
        return $r->OK;</syntaxhighlight>

The HTML format takes a bit more work.  We want to pass in more variables to the template and return the rendered template.

Here we go preparing the variables:

<syntaxhighlight lang="perl">    } elsif ( $format eq 'html' ) {
        # these variables will get passed to the template
        my $vars = {
            menu_nav => $menu_nav,
            cat => $cat,
        };

        $vars->{cat_title} = $menu_nav->[0]->{title} if $cat;</syntaxhighlight>

And this is the call to render our template (more on making that next):

<syntaxhighlight lang="perl">        # Now we tell it what template to render and pass in our variables
        return DW::Template->render_template( 'nav.tt', $vars );</syntaxhighlight>

If my format isn't HTML or JSON, we throw a 404.

<syntaxhighlight lang="perl">    } else {
        # return 404 for an unknown format
        return $r->NOT_FOUND;
    }
}

1;</syntaxhighlight>

And that's the handler!

1. Creating a template

The template will be placed somewhere logical in <tt>$LJHOME/views</tt>.  This one will be <tt>[nav.tt](https://github.com/dreamwidth/dw-free/blob/develop/views/nav.tt)</tt>.  Currently, translation strings will go in <tt>nav.tt.text</tt>.

This section is a comment:

<syntaxhighlight lang="html4strict">
[%# nav.tt

Page that shows the sub-level navigation links given the top-level navigation header

%]</syntaxhighlight>

This section sets the title of the page.  If we have a category, it will be the category title.  Otherwise, it will use the ML translation of the title for the page.

<syntaxhighlight lang="html4strict">[%- IF cat; sections.title = cat_title; ELSE; sections.title = '.title' | ml; END -%]</syntaxhighlight>

This section creates the menu sections, applying code for each menu and each item in each menu.  If this isn't only displaying a category, it makes the title.  You can see the [html filter](http://template-toolkit.org/docs/manual/Filters.html#section_html) being used in places like <tt>[% menu.title | html %]</tt> to ensure that all HTML is safe, and the [url filter](http://template-toolkit.org/docs/manual/Filters.html#section_url) being used in <tt>[% menu_item.url | url %]</tt> to make sure that URL will be validly encoded.

<syntaxhighlight lang="html4strict">[% FOREACH menu = menu_nav %]
    [% IF NOT cat %]<h2 class="[% menu.name %]">[% menu.title | html %]</h2>[% END %]
    <ul>
    [% FOREACH menu_item = menu.items %]
        <li><a href="[% menu_item.url | url %]">[% menu_item.text | html %]</a></li>
    [% END %]
    </ul>
[% END %]
</syntaxhighlight>

That template is all that's required to render the HTML for the nav page!  You can see it [live on Dreamwidth](http://www.dreamwidth.org/nav).