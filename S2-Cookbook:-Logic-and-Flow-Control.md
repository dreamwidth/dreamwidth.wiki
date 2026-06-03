## Perform actions based on conditions
## Cycle through every member of an array
```s2
var string[] items = ["sock", "pants", "shirt", "skirt", "scarf"];

print "<ul>";
foreach var string item ( $items ) {
    print "<li>$item</li>";
}
print "</ul>";
```

## Cycle through every member of an associative array
```s2
var string{} fruits = {"apple" => "red", "lemon" => "yellow", "grape" => "purple"};

print "<ul>";
foreach var string fruit ( $fruits ) {
    var string color = $fruits{$fruit};
    print "<li>$fruit: $color</li>";
}
print "</ul>";
```

## Group together multiple conditions
