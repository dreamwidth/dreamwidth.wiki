1. Handlers

  1. Authas forms

Here is an example of getting an authas form from the controller:

<syntaxhighlight lang="perl">
my ( $ok, $rv ) = controller( authas => 1 );
return $rv unless $ok;
</syntaxhighlight>

The authas form is `authas_html` inside of $rv and can be passed into the template.

  1. Form authentication

Just like above, form authentication in handled in the controller:

<syntaxhighlight lang="perl">
my ( $ok, $rv ) = controller( form_auth => 1 );
return $rv unless $ok;
</syntaxhighlight>

If, for some justified reason, you have form submission and need there to be NO form authentication, you should explicitly do so:

<syntaxhighlight lang="perl">
my ( $ok, $rv ) = controller( form_auth => 0 );
return $rv unless $ok;
</syntaxhighlight>

Make sure to comment why this needs to happen.

You can, of course, combine both <tt>authas</tt> and <tt>form_auth</tt> in the controller call:

<syntaxhighlight lang="perl">
my ( $ok, $rv ) = controller( authas => 1, form_auth => 1 );
return $rv unless $ok;
</syntaxhighlight>

  1. GET arguments

Contained in a request's `get_args`:

<syntaxhighlight lang="perl">
my $r = DW::Request->get;
$r->get_args->{id}->{core}
</syntaxhighlight>

  1. POST arguments

Contained in a request's `post_args`:

<syntaxhighlight lang="perl">
my $r = DW::Request->get;
$r->post_args->{core}
</syntaxhighlight>

1. Templates

  1. Authas forms

Authas forms--the forms that ask which journal/community a user is working on at the moment--should not be generated in the template.  They should use the return value given by the controller above and passed in with the template variables:

`[%- authas_html -%]`

  1. Form authentication

Any POST method form  will need to include a form authentication:

`[% dw.form_auth() %]`

  1. Form elements

    1. Textbox

```
[%- form.textbox( label = dw.ml( '.email.user' )
        name = 'bounce_email'
        size = 25
)
-%]
```

    1. Hidden

`[% form.hidden( name = "parid_hidden", value = parid ) %]`

    1. Checkbox

```
[%- form.checkbox( label = dw.ml( ".put.in.queue" )
        name = "touch"
        id = "touch"
) -%]
```

    1. Select

Here is an example that creates the items array that it passes it in:

```
[% '.createlayer.layoutspecific.label.type' | ml %]
[% layer_types = [
    "theme", dw.ml( '.createlayer.layoutspecific.select.theme' ),
    "i18n", dw.ml( '.createlayer.layoutspecific.select.language' ),
    "user", dw.ml( '.createlayer.layoutspecific.select.user2' ),
] %]
[% form.select( name = 'type', items = layer_types ) %]
```

It's also possible to just use an array given to the template by the handler.

    1. Radio

Here is an example of a radio form input in a legend fieldset with two radio buttons:

<pre><fieldset>
<legend><span>[% ".label.post_as" | ml %]</span></legend>
[%- form.hidden( id = "poster_remote", name = "poster_remote", value = remote.user ) -%]
<ul><li>[%-
    form.radio( label = remote.user
        name = "post_as"
        id = "post_as_remote"

        value = "remote"
        default = ( post_as == "remote" )
    ) -%]</li>
    <li>[%- post_as_other_label = ".label.post_as_other" | ml;
    form.radio( label = post_as_other_label
        name = "post_as"
        id = "post_as_other"

        value = "other"
        default = ( post_as == "other" )
    ) -%]</li></ul>
</fieldset></pre>

    1. Submit

`[% form.submit( name = "action:create", value = dw.ml( '.btn.layoutspecific.create' ) ) %]`