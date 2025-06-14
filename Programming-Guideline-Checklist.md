This is a quick checklist of the [Dev Programming Guidelines](Dev Programming Guidelines) page; go there for details.

  1. Code Formatting

- Check for whitespace:
  - Four spaces for indentation.  No tabs. (Easy check: <tt>cat -et</tt> command.)
  - No trailing whitespace.
  - Spaces around parenthesis and operators.  A space between if and the starting parens, spaces between method arg parens, etc.  Do not use spaces around hash indexes, however.
  - Suggested line break length at 120 characters.
- Do not use extraneous parentheses, including on methods that don't need it or on postfix conditionals.
- Use postfix conditionals -- ie, <tt>do_something() if $something;</tt>
- Use human logic -- unless instead of if not.
- Favor list assignment for local variables over multiple calls to shift.
- Don't quote hash literals -- <tt>$HASH{DATA}</tt>, not <tt>$HASH{'DATA'}</tt>
- Commenting: have you commented appropriately?
- Use Carp's croak/confess and die for error reporting

  1. DW Code Specific Conventions

- Use <tt>$LJ::HOME</tt> over $ENV{LJHOME}
- Use <tt>LJ::is_enabled()</tt> over $LJ::DISABLED
- Use <tt>$u->get_cap</tt> over <tt>LJ::get_cap($u, ...)</tt> (or add an accessor in <tt>LJ::User</tt>)
- English stripping is required for pages!
- New files need appropriate header/credit