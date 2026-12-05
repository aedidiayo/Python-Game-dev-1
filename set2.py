#creating a list
sample_list = [1,1,2,2,3,3]
sample_set = set(sample_list) #converting list into set using set()
print(f'{sample_set}\n')

#sets are not indexable lets try to print item at index 2
#print(sample_set[2]) #type error
#check if an element exists in the set
if 3 in sample_set:
    print("yes")
else:
    print("no")

#set operations
#1) Union
#2) intersection
#3) difference
#4) symmetric difference

a={1,2,3,4,5}
b={4,5,6,7,8}

#union of sets
#print(a.union(b),'\n')

#instersection of sets
#print(a.intersection(b),'\n')

#differnce of sets
#print("\n difference of a-b:",a.difference(b))
print("\n difference of b-a:",b.difference(a))

#sysmtric difference of sets
print("\n symmetric_difference of a-b:",a.symmetric_difference(b))

"""the symmetric differnce of two sets contains elements that are presnt
and present in the either set but not present in bothe sets"""
