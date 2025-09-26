from loguru import logger
# # Question 1

# tup = ([5,6],[6,7,8,9],[3])
# lst1 = []
# for lst in tup:
#     lst1 = lst1.extend(lst)

# print(tuple(lst1))
# # O(N) --> linear time complexity, O(N) --> linear space complexity

# # Question 2

# base_tup = (10,2,3,5)
# power_tup  = (3,6,4,3)

# res = ()
# for i in range(len(base_tup)):
#     for j in range(len(power_tup)):
#         if i == j:
#             res = res + (base_tup[i] ** power_tup[j],)

# print(res)
# # O(N2) --> quadratic time complexity, O(N) --> linear space complexity


# list1=[1,2,3,4,5,6]
# list2= [4,5,6,7,8]

# missing_in_list1 = set(list2) - set(list1)
# missing_in_list2 = set(list1) - set(list2)
# additional_values_in_list1 = set(list1) - set(list2)
# additional_values_in_list2 = set(list2) - set(list1)

# print(f"Missing Value in list1 = {list(missing_in_list1)}")
# print(f"Missing Value in list2 = {list(missing_in_list2)}")
# print(f"Addtional Values in list1 = {list(additional_values_in_list1)}")
# print(f"Addtional Values in list2 = {list(additional_values_in_list2)}")


# ar1 = [1, 5, 10, 20, 40, 80]
# ar2 = [6, 7, 20, 80, 100]
# ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

# common_elements = set(ar1).intersection(set(ar2),set(ar3))
# print(f"common elements in all three sets = {list(common_elements)}")


# ar1 = [1, 5, 10, 20, 40, 80]
# ar2 = [6, 7, 20, 80, 100]
# ar3 = [3, 4, 15, 20, 30, 70, 80, 120]

# res = set()

# for i in ar1:
#     if i in ar2 and i in ar3:
#         res.update({i})

# print(list(res))


# email = "random123@gmail.com"
# splitted_mail = email.split("@")
# email_part = splitted_mail[0]

# masked_part = "*" * (len(email_part)-2)

# print(f"{email_part[0]}{masked_part}{email_part[-1]}@{splitted_mail[1]}")


# data = ["/region//us-east-a/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.2/file_path//usr/bin/test1.csv",
# "/region//us-east-b/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.156.2/file_path/teams/bin/test1.csv",
# "/region//us-east-c/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.151.2/file_path/teams/bin/test1.csv",
# "/region/japan/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.22/file_path/data/bin/test1.csv",
# "/region/india/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.167.2/file_path//usr/bin/test1.csv",
# "/region//us-east-a/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.179.28/file_path//usr/bin/test1.csv",
# "/region//us-east-b/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.31/file_path/worklog/bin/test1.csv",
# "/region//us-east-c/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.151.2/file_path//tmp/bin/test1.csv"]

# unique_ip = set()
# for file_name in data:
#     new_list = file_name.split("/")
#     for element in new_list:
#         if element.startswith('10'):
#             unique_ip.update({element})

# print(list(unique_ip))

# # Time comp = O(n2)
# # Space comp = O(n)

# lst = ['sfsfd','saf','asdfaf']

# joined = ",".join(lst)
# print(joined)

# email = ["branesh@gmail.com","ram@hotmail.com"]

# result_email=[]
# for i in email:
#     print(i)
#     temp = i[0]
#     print(temp)
#     for x in range(1,len(i)):
#         if i[x+1] == '@':
#             temp += i[x:]
#             result_email.append(temp)
#             break
#         else:
#             print(x)
#             temp += "*"

# print(result_email)

"""land_dimen = 100 x 100
gardern_dimen = 100 x 20
home_dimen = 80 x 60
"""
# cost_pr_sqft = 10

# def area(length,breadth):
#     return length*breadth

# land_area,gardern_area,home_area = area(100,100), area(100,20), area(80,60)

# grass_area = land_area - gardern_area - home_area
# total_grass_cost = grass_area * cost_pr_sqft
# print(f"Total cost for grass = {total_grass_cost} rupees")

# def total_amount(*args, discount=0.1):
#     amount = 0
#     for price in args:
#         amount+=price
#     final_amount = amount - (amount*discount)
#     return final_amount

# print(total_amount(2,2,2,2,2,discount = 0.2))


# def summ(*args):
#     total = 0
#     for num in args:
#         total += num
#     return total
# def numbers():
#     num1 = int(input("Enter 1st number: "))
#     num2 = int(input("Enter another number: "))
#     numbers_to_add = (num1,num2,)
#     while num2 != "=":
#         num2 = (input("Enter another number or '=' for result: "))
#         if num2 != "=":
#             values=values + (int(num2),)
#         else:
#             break
#     return summ(*numbers_to_add)

# result = numbers()
# print(result)


# def writing_logs(user_id = 1, **kwargs):
#     file = open("log_file.txt", 'a')
#     user_line = f"User ID: {user_id},"
#     lines = ""
#     for key,value in kwargs.items():
#         lines = lines + f"{key} = {value}, "
#     file.write(f"{user_line} {lines.strip(", ")}\n")
#     file.close()

# writing_logs(user_id="user_1", Status = 200, Message="Success")

# def file_validation(path_to_file):
#     with open(path_to_file, "r") as file:
#         try:
#             columns = file.readline()
#             lines = file.readlines()
#             unique_rows = set()

#             if not columns:
#                 raise Exception("File is empty")

#             lines = [line for line in lines if line.strip()]
#             if not lines:
#                 raise Exception("There is NO DATA")

#             for line in lines:
#                 try:
#                     data = line.strip().split(',')
#                     if len(data) < len(columns.split(",")):
#                         raise Exception("value missing for a column")

#                     if not (data[1].startswith('"') and data[1].endswith('"')):
#                         raise Exception(f"{line.strip()} : has datatype issue")
#                     elif not (data[3].startswith('"') and data[3].endswith('"')):
#                         raise Exception(f"{line.strip()} : has datatype issue")
#                     else:
#                         cleaned_name = data[1].strip('"').strip()
#                         cleaned_gender = data[3].strip('"').strip()
#                         cleaned_data = f"{data[0]},{cleaned_name},{data[2]},{cleaned_gender}"
#                         unique_rows.add(cleaned_data)
#                 except Exception as e:
#                     print(e)
#         except Exception as e:
#             print(e)
#     return unique_rows

# print(file_validation("assignment.txt"))

# import configparser
# # brick size lxbxh = 1ft x 0.5ft x 0.5ft
# # room size = 10ft x 10ft

# config = configparser.ConfigParser()
# config.read(r"C:\Users\purus\sample\room_config.ini")

# brick_size = int(config["brick"]["length"]) * float(config["brick"]["height"])

# def total_bricks_per_room(length, breadth, height):
#     bricks_in_length_side_per_wall = (length * height) / brick_size
#     bricks_in_breadth_side_per_wall = (breadth * height) / brick_size
#     bricks_in_celing = (length * breadth) / brick_size

#     return (2* bricks_in_length_side_per_wall) + (2* bricks_in_breadth_side_per_wall) + bricks_in_celing

# def total_cost_ofbricks(room_length, room_breadth, room_height, no_of_rooms = 1):
#     total_bricks = 0
#     for room in range(1,int(no_of_rooms)+1):
#         if room == 1:
#             total_bricks += total_bricks_per_room(room_length, room_breadth, room_height)
#         else:
#             total_bricks += (total_bricks_per_room(room_length, room_breadth, room_height) - ((room_breadth * room_height) / brick_size))
#     return f"Total Cost of Bricks for {no_of_rooms} rooms = {total_bricks * float(config['brick']['cost'])}"

# print(total_cost_ofbricks(10,10,20,2))

# import configparser

# config = configparser.ConfigParser()
# config.read(r"C:\Users\purus\sample\book_cost.ini")

# student_details = {
#     1: ["Maths","History"],
#     2: ["Biology","Chemistry","History"],
#     3: ["Science"]
# }
# cost_per_student = {}

# for student,subjects in student_details.items():
#     cost = 0
#     for sub in subjects:
#         cost += int(config["books"][sub.lower()])
#     cost_per_student.update({student:cost})

# print(cost_per_student)

import configparser

config = configparser.ConfigParser()
config.read(r"C:\Users\purus\sample\book_cost.ini")


student_details = {
    1: ["Maths", "History"],
    2: ["Biology", "Chemistry", "History"],
    3: ["Science"]
}


def cost_of_books_per_student(student_with_book_cost):
    cost_per_student = {}

    for student, subjects in student_with_book_cost.items():
        cost = 0
        for sub in subjects:
            cost += int(config["books"][sub.lower()])

        if len(subjects) >= 2:
            cost = cost - (cost*0.1)
        cost_per_student[student] = cost
    return cost_per_student


print(cost_of_books_per_student(student_details))
