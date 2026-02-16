set1={1, 2, 3, 4, 5,6,7,8,9,10}
set3={1,31,3,11,5}
union_set=set1.union(set3)
print("Union of set1 and set3:", union_set)
intersection_set=set1.intersection(set3)
print("Intersection of set1 and set3:", intersection_set)
diff=set1.difference(set3)
print("Difference of set1 and set3:", diff)
sd=set1.symmetric_difference(set3)
print("Symmetric difference of set1 and set3:", sd)