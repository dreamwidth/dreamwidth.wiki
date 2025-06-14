1. Access an item of an array or associative array

<syntaxhighlight lang="s2">
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
var string{} fruits = {"apple" => "red", "lemon" => "yellow", "grape" => "purple"};

  1. Accessing an array

1. sock
print $items[0];
1. pants
print $items[1];

  1. Accessing an associative array

1. red
print $fruits{"apple"};
1. yellow
print $fruits{"lemon"};
1. purple
print $fruits{"grape"};
</syntaxhighlight>

  1. Cycle through all the items of an array or associative array

Please see the recipes:

- [Cycle through every member of an array](S2_Cookbook:_Logic_and_Flow_Control#Cycle_through_every_member_of_an_array)
- [Cycle through every member of an associative array](S2_Cookbook:_Logic_and_Flow_Control#Cycle_through_every_member_of_an_associative_array)

  1. Get the number of items in an array or associative array

Use the `size` keyword:

<syntaxhighlight lang="s2">
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
var int items_length = size $items;

var string{} fruits = {"apple" => "red", "lemon" => "yellow", "grape" => "purple"};
var int fruits_length = size $fruits;

1. Items: 5; Fruits: 3
print "Items: $items_length; Fruits: $fruits_length";
</syntaxhighlight>

  1. Get the last item of an array

When you use a negative number as the index to an array, the count starts from the end of the array:

<syntaxhighlight lang="s2">
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
1. scarf
print $items[-1];
1. skirt
print $items[-2];
</syntaxhighlight>

  1. Get a random array item

Use the `rand` function to get an index within the array's range:

<syntaxhighlight lang="s2">
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
1. goes from 0 to size-1 in indexing
var int random = rand(0, size $items - 1 );
var string pick = $items[$random];
print "Pick: $pick (item $random)";
</syntaxhighlight>

You can even do it entirely inline:

<syntaxhighlight lang="s2">
var string pick = $items[rand(0, size $items - 1 )];
</syntaxhighlight>

  1. Reverse an array

Use the `reverse` keyword to reverse an array:

<syntaxhighlight lang="s2">
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];

1. scarf, skirt, shirt, pants, sock,
foreach var string item ( reverse $items ) {
    print "$item, ";
}</syntaxhighlight>