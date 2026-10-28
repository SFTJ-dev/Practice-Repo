fruits = []

add = input("Enter a fruit: ")
fruits.append(add)
fruits.append(add)

for x in fruits:
  if len(fruits) == 2:
    print(f'good length')
    break
  else:
      print(f'length not 2')