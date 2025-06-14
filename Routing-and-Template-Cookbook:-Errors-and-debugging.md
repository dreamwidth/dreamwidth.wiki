This section is about how to serve errors and strategies for debugging.

1. Handlers

1. Templates

  1. Dumping variable contents for debugging

If you're trying to debug problems with your template, you might find the [Dumper](http://template-toolkit.org/docs/modules/Template/Plugin/Dumper.html) TT plugin useful to peek inside the contents of your variables.

<syntaxhighlight lang="html4strict">
[% USE Dumper %]
[% Dumper.dump(variable) %]
</syntaxhighlight>

Dumping a variable will output its contents--so, a hash for instance, will have all its keys and values printed.