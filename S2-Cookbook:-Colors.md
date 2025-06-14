To work with colors we use the [Color](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#class.Color) class.  With it, you can work with RGB or HSL values.

  1. Creating a color from a hex string

You can create a new `Color` variable from a valid hex string just by assigning the string to the variable.  If the string isn't a valid color, the resulting variable will be undefined.

<syntaxhighlight lang="s2">"""```
""";

var Color white = "#FFF";
1. prints "#ffffff"
print $white + "\n";
$white = "#000000";
print $white + "\n";

1. $invalid will end up undefined
var Color invalid = "none";
1. prints nothing
print $invalid;

1. prints "Not defined!"
if ( not defined $invalid ) {
   print "Not defined!\n";
}

"""
```""";</syntaxhighlight>

  1. Making a copy of a color

  1. Getting the hex string from a color

Unlike most objects, you can assign directly between strings and Color objects.  You can use a Color class' member variable `as_string`.

<syntaxhighlight lang="s2">
"""```
""";

var Color white = "#FFF";
var string background = $white;

1. prints "#ffffff"
print $background + "\n";

$background = $white.as_string;
1. prints "#ffffff"
print $background + "\n";

"""
```""";

</syntaxhighlight>

  1. Blending two colors together

If you want a straight up average between two colors:

<syntaxhighlight lang="s2">
var Color white = "#FFF";
var Color black = "#000";
var Color mix = $white->average($black);

1. prints "#808080"
print $mix;
</syntaxhighlight>

If you want to blend one color with another at a certain percentage/weight:

<syntaxhighlight lang="s2">
var Color white = "#FFF";
var Color black = "#000";
1. 75% black, 25% white
var Color mix = $white->blend($black, 75);

1. prints "#404040"
print $mix;
</syntaxhighlight>

  1. Getting a lighter or darker version of a color

Use the `lighter` and `darker` functions of the Color class:

<syntaxhighlight lang="s2">
"""```
""";

var Color dark_blue = "#111A91";
1. prints #111a91
print $dark_blue + "\n";

var Color lighter_blue = $dark_blue->lighter();
1. prints #1824c6
print $lighter_blue + "\n";

var Color even_lighter_blue = $dark_blue->lighter(60);
1. print #3340e7
print $even_lighter_blue + "\n";

var Color light_blue = "#6F93E7";
1. prints #6f93e7
print $light_blue + "\n";

var Color darker_blue = $light_blue->darker();
1. prints #3c6dde
print $darker_blue + "\n";

var Color even_darker_blue = $light_blue->darker(60);
1. prints #2050be
print $even_darker_blue + "\n";

"""
```""";
</syntaxhighlight>

  1. Getting the inverse of a color

Use the `inverse` function of the Color class:

<syntaxhighlight lang="s2">
"""```
""";

var Color dark_blue = "#111A91";
1. prints #111a91
print $dark_blue + "\n";

var Color inverse_blue = $dark_blue->inverse();
1. prints #eee56e
print $inverse_blue + "\n";

"""
```""";
</syntaxhighlight>

  1. Getting a color's values

There are functions to access both RGB and HSL values:

<syntaxhighlight lang="s2">
"""```
""";

var Color dark_blue = "#111A91";
1. prints "#111a91"
print $dark_blue + "\n";

1. prints "R: 17 G: 26 B: 145"
print "R: " + $dark_blue->red() +
      " G: " + $dark_blue->green() +
      " B: " + $dark_blue->blue() + "\n";

1. prints "H: 167 S: 201 L: 81"
print "H: " + $dark_blue->hue() +
      " S: " + $dark_blue->saturation() +
      " L: " + $dark_blue->lightness() + "\n";

"""
```""";
</syntaxhighlight>

  1. Altering a color's values

You can alter a color's RGB values, too:

<syntaxhighlight lang="s2">
"""```
""";

var Color dark_blue = "#111A91";
1. prints "#111a91"
print $dark_blue + "\n";

1. prints "#281a91"
$dark_blue->red(40);
print $dark_blue + "\n";

1. prints "#28b491"
$dark_blue->green(180);
print $dark_blue + "\n";

1. prints "#28b4c8"
$dark_blue->blue(200);
print $dark_blue + "\n";

1. setting hue, saturation, lightness seem to be broken currently?

"""
```""";
</syntaxhighlight>