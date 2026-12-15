#Exercises: Level 1
# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

#1
print(len(it_companies))

#2
it_companies.add("twitter")
print(it_companies)

#3
it_companies.update(["tesla", "spacex", "stark"])
print(it_companies)

#4
it_companies.remove("Google")
print(it_companies)

#5
#If the item is not found remove() method will raise errors, so it is good to check if the item exist in the given set. However, discard() method doesn't raise any errors.


#Exercises: Level 2
#1
c = A.union(B)
print(c)

#2
c = A.intersection(B)
print(c)

#3
print(A.issubset(B))

#4
print(A.isdisjoint(B))

#5
print(A.union(B))   
print(B.union(A))   


#6
c = A.symmetric_difference(B)
print(c)


#7
del A
del B



#Exercises: Level 3
#1
age = [22, 19, 24, 25, 26, 24, 25, 24]

age_set = set(age)

print("List:", age)
print("Set: ", age_set)
print("List length:", len(age))        # 8
print("Set length: ", len(age_set))    # 5

if len(age) > len(age_set):
    print("The list is bigger.")
elif len(age) < len(age_set):
    print("The set is bigger.")
else:
    print("They are the same length (no duplicates).")

#2
""""string — immutable, ordered, indexable text; duplicates OK.

List — mutable, ordered, indexable sequence; duplicates OK.

Tuple — immutable, ordered, indexable sequence; duplicates OK.

Set — mutable, unordered, unindexed, no duplicates; supports math set operations"""

#3
words = sentence.split()
unique = set(words)
print("Unique words:", unique)