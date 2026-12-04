#1
x = []

#2
fruits = ["apple", "banana", "orange", "lemon", "lime", "grape "]
print(fruits)

#3
print(len(fruits))

#4
print(fruits[0])
print(fruits[len(fruits) //2])
print(fruits[-1])

#5
mixed_data_types =["john", 25 , 5.11, "single",  "bokoroad"]

#6
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

#7
print(it_companies)

#8
print(len(it_companies))

#9
print(it_companies[0])
print(it_companies[3])
print(it_companies[-1])

#10
it_companies[1] ="Tesla"
print(it_companies)


#11
it_companies.append("Meta")
print(it_companies)

#12
it_companies.insert(3, "Meta")
print(it_companies)


#13
it_companies[3] = it_companies[3].upper()
print(it_companies)

#14
joined = "#;  ".join(it_companies)
print(joined)          # ✅ prints the joined string
print(it_companies) 


#15
does_exist = "Apple" in it_companies
print(does_exist) 

#16
it_companies.sort()
print(it_companies)


#17
it_companies.sort(reverse=True)
print(it_companies)

#18
it_companies = it_companies[0:3]
print(it_companies)

#19
it_companies = it_companies[-3:]
print(it_companies)

#20
mid = len(it_companies) // 2          # 4
it_companies = it_companies[:mid-1] + it_companies[mid+1:]
print(it_companies)


#21
it_companies.pop(0)
print(it_companies)

#22
print(len(it_companies), it_companies)
mid = len(it_companies) // 2
if len(it_companies) % 2 == 0:
    del it_companies[mid-1:mid+1]
else:
    del it_companies[mid]
print(it_companies)

#23
#it_companies.pop()
#print(it_companies)

#24
#it_companies.clear()
#print(it_companies)


#25
#it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
#it_companies.pop()
#print(it_companies)


#26
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

full_stack = front_end + back_end
print(full_stack)


#27
idx = full_stack.index('Redux')
full_stack.insert(idx + 1, 'python')
full_stack.insert(idx + 2, 'SQL')

print(full_stack)




#EXERCISE LEVEL 2



