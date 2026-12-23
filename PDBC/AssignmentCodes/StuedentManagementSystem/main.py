import mysql.connector
con=mysql.connector.connect(host="localhost",user="root",password="mohit123",database="School_management")

cur=con.cursor()
# name=input("Enter Your Name to Insert ")
# course=input("Enter Your Course ")
# id=int(input("Enter Your ID : "))
# cur.execute("insert into student values(%s,%s,%s)", (id,name,course))
# con.commit()
# print("Record INserted SuccessFully ")
# print(cur.rowcount)

# cur.execute("select*from student where id=%s ",(1,))
# result=cur.fetchmany(2)
# for i in result:
#     print(i)

# result=cur.fetchmany(2)
# for i in result:
#     print(i)

# print("Select command run successfully ")
#UPDATE 
# cur.execute("update student set name=%s where id=%s",("Divesh",3,))
# con.commit()
# print("Updated SuccessFully ")
# cur.execute("select*from student ")
# result=cur.fetchall()
# for row in result:
#     print(row)
# con.close()
# print("Program Ended SuccessFully ")


#DElete Operation 
# cur.execute("select name from student ")
# result=cur.fetchall()
# for i in result:
#     print(i)

# print("Data Selected SuccessFully ")

# cur.execute("delete from student where id=%s ",(4,))
# con.commit()
# print("Record Deleted SuccessFully ")
# cur.execute("select name from student ")
# result=cur.fetchall()
# for i in result:
#     print(i)

# print("Data Selected SuccessFully ")