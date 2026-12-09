#1
empty_tuple = ()

#2
brothers = ("john", "mark", "eric", "luke")
sister = ("erica", "mary", "jessica" )

#3
siblings = brothers + sister
print(siblings)


#4
print(len(siblings))

#5
father = ("jacob",)
mother =("gold",)

family_members = father + mother + siblings
print(family_members)



#Exercises: Level 2
#1
father, mother, *siblings = family_members
print(father)
print(mother)
print(siblings)

#2
fruits = ("banana", "orange", "mango", "lemon")
vegetables = ("tomato", "potato", "cabbage", "onion", "carrot")
animal_products = ("milk", "meat", "butter", "yogurt")
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)

#3
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)       # ['apple', 'banana', ..., 'meat']
print(type(food_stuff_lt))  # <class 'list'>


#4
print(food_stuff_tp[4]) 


#5
print(food_stuff_lt[:3])       # ['apple', 'banana', 'orange']
print(food_stuff_lt[-3:])      # ['milk', 'egg', 'meat']

#6
del food_stuff_tp

#7
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries) 
print('iceland' in nordic_countries)