def longest(num_list):
  list_len = len(num_list)
  highest = num_list[0]
  highest_list = num_list[0:1]
  for x in range(list_len):
    for n in range(x, list_len):
      sub_string = num_list[x:n+1]
      total = sum(sub_string)
      if total>highest:
        highest = total
        highest_list=sub_string
  return highest_list, highest

print(longest([-1,-2,3]))