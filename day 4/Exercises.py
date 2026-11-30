#1
x = ['Thirty', 'Days', 'Of', 'Python']
result = ' '.join(x)
print(result)

#2
x = ['Coding', 'For' , 'All']
result = " " .join(x)
print(result)

#3
company = ("coding for All")

#4
company = ("Coding for All")
print(company)

#5
company = ("Coding for All")
print(len(company))

#6
print(company.upper())

#7
print(company.lower())

#8
print(company.capitalize())
print(company.title())
print(company.swapcase())


#9
print(company[7:14])


#10
print(company.find("Coding"))


#11
print(company.replace("Coding", "Python"))

#12
print(company.replace("All", "Everyone"))


#13
print(company.split())


#14
x = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print(x.split(", "))

#15
print(company[0])


#16
print(company[-1])


#17
print(repr(company[10]))


#18
meme = 'Python For Everyone'
print(meme.replace("Python", "Everyone"))


#19
phrase = "Coding For All"
words = phrase.split(" ")    # what will this give?
print(words)


#20
print(phrase.index("C"))

#21
print(phrase.index("F"))

#22
print(phrase.rindex("l"))


#23
sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence.index("because"))

#24
print(sentence.rindex("because"))

#25
print(sentence[31:54])

#26
print(sentence.find('because'))

#27
print(sentence[31:54])

#28
print(phrase.startswith("coding"))

#29
print(phrase.endswith("coding"))

#30
print(phrase.strip())

#31
#'thirty_days_of_python'

#32
lib =['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print('# '.join(lib))

#33
print('I am enjoying this challenge.\n I just wonder what is next.')

#34
print('Name\t\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki')


#35
radius = 10
area = 3.14 * radius ** 2
result = 'The area of a circle with radius {} is {} meters square.'.format(radius, area)
print(result)


#36
print('8 + 6 = {}'.format(8 + 6))
print('8 - 6 = {}'.format(8 - 6))
print('8 * 6 = {}'.format(8 * 6))
print('8 / 6 = {:.2f}'.format(8 / 6))
print('8 % 6 = {}'.format(8 % 6))
print('8 // 6 = {}'.format(8 // 6))
print('8 ** 6 = {}'.format(8 ** 6))

