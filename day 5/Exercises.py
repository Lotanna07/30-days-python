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
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# 1. Sort the list and find min and max
ages.sort()
print("Sorted:", ages)                  # [19, 19, 20, 22, 24, 24, 24, 25, 25, 26]
min_age = min(ages)
max_age = max(ages)
print("Min:", min_age, "Max:", max_age) # Min: 19 Max: 26

# 2. Add min and max again to the list
ages.append(min_age)
ages.append(max_age)
ages.sort()   # keep sorted so the median is easy
print("After adding:", ages)
# [19, 19, 19, 20, 22, 24, 24, 24, 25, 25, 26, 26]

# 3. Median
n = len(ages)
if n % 2 == 0:   # even number of items → average the two middle ones
    median = (ages[n//2 - 1] + ages[n//2]) / 2
else:            # odd → the exact middle item
    median = ages[n//2]
print("Median:", median)                # 24.0

# 4. Average
average = sum(ages) / len(ages)
print("Average:", average)              # 22.75

# 5. Range
print("Range:", max(ages) - min(ages))  # 7

# 6. Compare abs(min - average) and abs(max - average)
print("abs(min - average):", abs(min_age - average))  # 3.75
print("abs(max - average):", abs(max_age - average))  # 3.25

countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];
#1
n = len(countries)
mid = n // 2

if n % 2 == 0:
    middle = [countries[mid - 1], countries[mid]]   # two middles
else:
    middle = [countries[mid]]                       # one middle

print(middle)   # ['Lesotho']

#2
if n % 2 == 0:
    first_half  = countries[:mid]
    second_half = countries[mid:]
else:
    first_half  = countries[:mid + 1]   # 98 items
    second_half = countries[mid + 1:]   # 97 items

print(len(first_half))    # 98
print(len(second_half))   # 97

#3
scandic_list = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

first, second, third, *scandic = scandic_list

print(first)    # China
print(second)   # Russia
print(third)    # USA
print(scandic)  # ['Finland', 'Sweden', 'Norway', 'Denmark']



