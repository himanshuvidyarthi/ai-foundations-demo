# # num = int(input("Enter a number: "))
# # result = 10/num

# try:
#     num = int(input("Enter a number: "))
#     result = 10/num 

#     print(result)

# except ZeroDivisionError:
#     print("You cannot divide by zero")

# except ValueError:
#     print("Please enter a valid number")

# # except:
# #     print("Error Occured!")

# else:
#     print("Error Occured")/




# file = open("data.txt", "r")

try:
    file = open("data.txt", "r")
    content = file.read()
    printt(content)
except FileNotFoundError:
    print("File not found!")

finally:
    print("Exception Completed")
