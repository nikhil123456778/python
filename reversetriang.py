# # Pattern:
# # 11111
# # 2222
# # 333
# # 44
# # 5

# rows = 5
# for i in range(1, rows + 1):
#     print(str(i) * (rows - i + 1))

# Pattern:
# 11111
# 2222
# 333
# 44
# 5

rows = 5  # total number of rows

for i in range(1, rows + 1):        # outer loop for numbers (1 to 5)
    for j in range(rows - i + 1):    # inner loop for printing
        print(i, end="")             # print number in same line
    print()                          # move to next line after each row

