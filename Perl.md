1. Beginning programming in Perl

- [Introduction to Perl](http://perldoc.perl.org/perlintro.html)
- [Beginning Perl](http://www.perl.org/books/beginning-perl/) -- PDFs of chapters of Beginning Perl.
- [Perl.org Tutorials](http://perldoc.perl.org/index-tutorials.html)

  1. Perl Documentation
- [Manual Pages](http://perldoc.perl.org/perl.html)
- [Module documentation](http://search.cpan.org/)
- [FAQ](http://faq.perl.org/)
- Too, a linux or Mac OS X machine with Perl installed will almost always have the <tt>perldoc</tt> tool installed...so if you like, you can also access all of the above information from the command line:
  - <tt>perldoc perl</tt> will give you a list of all the main perldoc pages
  - <tt>perldoc *Module::Name*</tt> gives you documentation for that module
  - <tt>perldoc -f *function*</tt> shows the documentation for that function
  - <tt>perldoc -q *search-term*</tt> searches the Perl FAQ for the term given
  - and of course <tt>perldoc perldoc</tt> tells you more about how to use <tt>perldoc</tt> =)

    1. Commonly referenced perldoc pages

- [perlsyn](http://perldoc.perl.org/perlsyn.html) - Perl syntax
- [perlop](http://perldoc.perl.org/perlop.html) - Perl operators
- [perlfunc](http://perldoc.perl.org/perlfunc.html) - Perl functions
- [perlvar](http://perldoc.perl.org/perlvar.html) - Perl special variables
- [perlreref](http://perldoc.perl.org/perlreref.html) - Perl-style regular expression reference
- [perlmodlib](http://perldoc.perl.org/perlmodlib.html) - The Perl Standard Module Library

  1. Regular Expressions

Perl programmers tend to make extensive use of regular expressions, but they are also used in many other tools (eg vim, less, grep).

- Jeremy Friedl's book [Mastering Regular Expressions](http://www.amazon.com/Mastering-Regular-Expressions-Jeffrey-Friedl/dp/0596528124/) is an excellent primer.

  1. Perl Tips

    1. Strings

      1. Interpolating variables inside text

Most of the time, you can simply place a variable inside a double-quoted string, and Perl will expand it for you in the way you want:

```perl
my $foo = "Kim";
print "Hi, $foo!";     # prints «Hi, Kim!»
```

But if the variable name is ambiguous, you can use {} characters to set it apart like so:

```perl
$string = "${foo}worthy"
```

And this way it won't get confused with another variable like <tt>$foow</tt>, or <tt>$fooworth</tt>, or what have you.

      1. Clarifying complicated string constructions using <tt>printf()</tt> or <tt>sprintf()</tt>

When you're trying to build up a complex string by assembling many different variables and bits of text, things can quickly get unreadable:

```perl
my $msg = "At " . DateTime->now() . ", " . $user->name . " did $action" .
    ", which made " . $action->object . " become " . $action->result . ".";
```

The Perl function <tt>[sprintf()](http://perldoc.perl.org/functions/sprintf.html)</tt> lets you build up strings using a kind of mini-templating language.  You specify the literal text you want first, with markers that indicate where you want to insert a variable.  For instance, <tt>%s</tt> means "insert a string here".  Then list the variables you want inserted.

So, the above example could be reformatted like this:

```perl
my $msg = sprintf("At %s, %s did %s, which made %s become %s.",
    DateTime->now(), $user->name, $action, $action->object, $action->result);
```

<tt>[printf()](http://perldoc.perl.org/functions/printf.html)</tt> works the same as <tt>sprintf()</tt>, except it immediately prints the string you built -- so, <tt>printf(*blah*)</tt> is pretty much the same as <tt>print sprintf(*blah*)</tt>.