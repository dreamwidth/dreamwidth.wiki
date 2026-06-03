## Access an item of an array or associative array
```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
var string{} fruits = {"apple" => "red", "lemon" => "yellow", "grape" => "purple"};

## Accessing an array

# sock
print $items[0];
# pants
print $items[1];

## Accessing an associative array

# red
print $fruits{"apple"};
# yellow
print $fruits{"lemon"};
# purple
print $fruits{"grape"};
```

## Cycle through all the items of an array or associative array
Please see the recipes:

- [Cycle through every member of an array](<S2_Cookbook:_Logic_and_Flow_Control#cycle_through_every_member_of_an_array>)
- [Cycle through every member of an associative array](<S2_Cookbook:_Logic_and_Flow_Control#cycle_through_every_member_of_an_associative_array>)

## Get the number of items in an array or associative array
Use the `size` keyword:

```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
var int items_length = size $items;
 
var string{} fruits = {"apple" => "red", "lemon" => "yellow", "grape" => "purple"};
var int fruits_length = size $fruits;

# Items: 5; Fruits: 3
print "Items: $items_length; Fruits: $fruits_length";
```

## Get the last item of an array
When you use a negative number as the index to an array, the count starts from the end of the array:

```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
# scarf
print $items[-1];
# skirt
print $items[-2];
```

## Get a random array item
Use the `rand` function to get an index within the array's range:

```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];
# goes from 0 to size-1 in indexing
var int random = rand(0, size $items - 1 );
var string pick = $items[$random];
print "Pick: $pick (item $random)";
```

You can even do it entirely inline:

`var string pick = $items[rand(0, size $items - 1 )];`

## Reverse an array
Use the `reverse` keyword to reverse an array:

```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];

# scarf, skirt, shirt, pants, sock, 
foreach var string item ( reverse $items ) {
    print "$item, ";
}
```
