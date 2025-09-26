from itertools import count
from os import cpu_count
from loguru import logger

# lst = [21,324,4,32324,243,23,243]

# # logger.info(lst[-2:])
# logger.info(lst)

# lst.sort(reverse=True)

# logger.info(lst)

# for i in range(5):
#     print((i+1) * "* ")

# for i in range(1,101):
#     if i%2 ==0:
#         print(i,end=", ")

# for i in range(5,0,-1):
#     print( i * "* ")


paragraph = """ Ralph Kimball founded the Kimball Group. Since the mid-1980s, he has been the 
# data warehouse and business intelligence industry’s thought leader on the dimen
# sional approach. He has educated tens of thousands of IT professionals. The Toolkit 
# books written by Ralph and his colleagues have been the industry’s best sellers 
# since 1996. Prior to working at Metaphor and founding Red Brick Systems, Ralph 
# coinvented the Star workstation, the fi rst commercial product with windows, icons, 
# and a mouse, at Xerox’s Palo Alto Research Center (PARC). Ralph has a PhD in 
# electrical engineering from Stanford University"""

# para = paragraph.lower().split(" ")
# print(para)

# count = 0

# for the in para:
#     if the == 'the':
#         count +=1
#     else:
#         continue

# logger.info(f"Total number of 'the' in paragraph is {count}")

# lst = [202,265,89,76,12]
# number_to_insert = 15

# index = 0
# for i in range(len(lst)-1, index, -1):
#     if lst[i] > number_to_insert:
#         index = index - 1
#         break
#     else:
#         index = index

# lst.append(None)
# # print(lst)
# for i in range(index,index-1,-1):
#     lst[i] = lst[i-1]
# lst[index-1] = number_to_insert

# print(lst)

# lst.delete()


# n=5
# sum=0

# for i in range(1,n+1):
#     sum+=i
# logger.info(sum)

# n=5

# for i in range(1,n+1):
#     print(i*2,end=' ')

# n=4
# for i in range(1,n+1):
#     print("* " * i)

# for i in range(n,0,-1):
    #  print( i * "* ")

# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()

# n=5
# for i in range(n, 0,-1):
#     for j in range(1,i+1):
#         print(j ,end=" ")
#     print()

# n=7

# fb=[0,1]
# for i in range(n-2):
#     fb.append(fb[-1]+fb[-2])

# print(fb)

# nums = [10, 15, 20, 25, 30, 35, 40]

# for i in nums:
#     if i%2 == 0:
#         print(i, end=" ")

# num1 = int(input("enter the number: "))
# oper = input("enter the operator(+,-,*,/,=) : ")
# result = num1
# while oper in ("+","-","*","/"):
#     num2 = int(input("enter another number: "))
#     if oper == "+":
#         result = num1 + num2
#     elif oper == "-":
#         result = num1 - num2
#     elif oper == "*":
#         result = num1 * num2
#     else:
#         result = num1 / num2
#     num1 = result
#     oper = input("enter the operator(+,-,*,/,=) : ")
# print(result)

# lst = [1,2,3,4,5,6,7,8,9,10]
# def Even_odd_printer(num):
#     return "even" if num%2 == 0 else "odd"

# new = list(map(Even_odd_printer,lst))
# print(new)

# labour_cost = {"Mahesh":500, "Ramesh":400, "Mithilesh":400, "Sumesh":300, "Jagmohan":1000, "Rampyare":800}
# total = 0
# for i in range(50):
#     for labours in labour_cost:
#         total += labour_cost[labours]
# total = total - (3* labour_cost["Mahesh"]) - (7*labour_cost["Jagmohan"])
# print(total)

# data = {"DERF":0,"POENKN":10,"DD":7,"MAINDATA":[{"IDD":"d3454355","BDD":"5678hfjhjh","LINKID":4,"HeaderFields":[{"FieldTypeName":"H1","Value":"false"},{"FieldTypeName":"H2","Value":"148877564"},{"FieldTypeName":"H3","Value":"20230930"},{"FieldTypeName":"H4","Value":"20231130"},{"FieldTypeName":"H5","Value":"2441.56"},{"FieldTypeName":"H6","Value":"0.00"},{"FieldTypeName":"H7","Value":"2411.56"},{"FieldTypeName":"H8","Value":"EUR"},{"FieldTypeName":"H9","Value":"00115190035"},{"FieldTypeName":"H10","Value":""},{"FieldTypeName":"H11","Value":"4500575382"},{"FieldTypeName":"H12","Value":"0.00"},{"FieldTypeName":"H13","Value":""},{"FieldTypeName":"H14","Value":""},{"FieldTypeName":"H15","Value":"F0"},{"FieldTypeName":"H16","Value":"87"},{"FieldTypeName":"H17","Value":"0.00"},{"FieldTypeName":"H18","Value":""},{"FieldTypeName":"H19","Value":""},{"FieldTypeName":"H20","Value":"No"}],"CodingLines":[],"Tables":[{"N1":"233553","N2":"3555","N3":"ASDDDD","N4":"334324","N5":"900.00","N6":"1.29","N7":"387.00","N8":"","N9":"0.00","N10":"","N11":"","N12":"","N13":"","N14":""},{"N1":"765765","N2":"67657657","N3":"ADFDFF)","N4":"667657","N5":"1000.00","N6":"1.94","N7":"1940.00","N8":"","N9":"0.00","N10":"","N11":"","N12":"","N13":"","N14":""},{"N1":"67657","N2":"76576576576","N3":"SFDFFDFSDF","N4":"7667676","N5":"1000.00","N6":"0.11456","N7":"114.56","N8":"","N9":"0.00","N10":"","N11":"","N12":"","N13":"","N14":""}],"INININ":"148877564","SDRER":"null"},{"IDD":"frret5","BDD":"5trtry4566","LINKID":4,"HeaderFields":[{"FieldTypeName":"H1","Value":"false"},{"FieldTypeName":"H2","Value":"ICI2300397"},{"FieldTypeName":"H3","Value":"20231219"},{"FieldTypeName":"H4","Value":"20240331"},{"FieldTypeName":"H5","Value":"76.44"},{"FieldTypeName":"H6","Value":"0.00"},{"FieldTypeName":"H7","Value":"76.44"},{"FieldTypeName":"H8","Value":"INR"},{"FieldTypeName":"H9","Value":"56676765"},{"FieldTypeName":"H10","Value":""},{"FieldTypeName":"H11","Value":"0.00"},{"FieldTypeName":"H12","Value":""},{"FieldTypeName":"H13","Value":""},{"FieldTypeName":"H14","Value":"F1"},{"FieldTypeName":"H15","Value":"87"},{"FieldTypeName":"H16","Value":"0.00"},{"FieldTypeName":"H17","Value":""},{"FieldTypeName":"H18","Value":""}],"CodingLines":[{"CODE1":0.0,"CODE2":76.44,"CODE3":"5645654","CODE4":"","CodingFields":[{"FieldName":"COL1","Value":"223DD666"},{"FieldName":"COL2","Value":"3454545"},{"FieldName":"COL3","Value":""},{"FieldName":"COL5","Value":""},{"FieldName":"COL5","Value":""}]}],"Tables":[],"INININ":"DER3434","SDRER":"null"}],"Final":"JKHJKLH0909908"}

# count = 0
# for i in data["MAINDATA"]:
#     print(i)
#     for j in i["HeaderFields"]:
#         print(j.keys())        
#         if "FieldTypeName" in j.keys():
#             count +=1

# print(count)