Hooks are usually used to define business logic rules--for example, who to show the navstrip to, or what options to offer the navstrip.  Because of this, they are intended to be implemented by the people running the service, and they don't come automatically.  For a list of all hooks used in the code, look at the [hook list](hook list).

  1. Creating a hook

Basically, you define a hook and later in the main code check whether the hook exists and/or run it. Hooks are defined in <tt>$LJHOME/cgi-bin/DW/Hooks</tt> and named HookName.pm.

An example hook would be:

```perl
package DW::Hooks::$HookName; # same as filename

LJ::register_hook( 'hook_name', sub {
    # some logic.
    # return something
});

1;
```

(Note that you're going to want to have the [recommended file header](Dev_Programming_Guidelines#Source_file_headers_and_credit).)

Having HookName as a package is just for convenience--it makes it easier to match hooks to their functions and modules to hooks, so it's good practice to separate them and keep related hooks in separate files, even though you can register multiple hooks in a single file.

  1. Checking if a hook exists

Sometimes you'll want to check whether a hook exists (for example, to determine whether you should show a link to a page).  To do that, use something like:

```perl
if LJ::are_hooks('hook_name') {
    # logic here
}
```

  1. Using the hook

To run the hook, use something like:

```perl
LJ::run_hooks( 'hook_name', args... )
```

These args can be passed as a [hashref](http://www.cs.mcgill.ca/~abatko/computers/programming/perl/howto/hash/#use_hash_references) or directly, depending on the hook.