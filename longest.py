def longest(num_list):
  long_list = []
  new_list = num_list[:]
  list_len = len(num_list)
  highest = 0
  highest_list = []
  total = 0
  for x in range(list_len):
    del new_list[:x]
    a_list = new_list[:]
    for n in range(list_len):
      if n >0:
        del new_list[-n:]
      for a in new_list:
        total +=a
      if total > highest:
        highest = total
        total = 0
        highest_list = new_list[:]
        new_list = a_list[:]
      else: 
        total = 0
        new_list = a_list[:]
    new_list=num_list[:]
  return highest_list, highest

print(longest([1,5,-100,1,16,-5]))