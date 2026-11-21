import mysql.connector  as db

conn=db.connect(host ="localhost",
                port=3306,
                user="root",
                password="mohit123",
                database="pdbcpractice")
cursor=conn.cursor()
#id=int(input("Enter ID:"))
#name=input("Enter Name: ")
#salary=int(input("Enter Salary: "))

query=("insert into employee_pdbc(id,name,salary)values(%s,%s,%s)")

details=[
    (103,'pradeep',2000),
    (104,'Prince',3000)
]
cursor.executemany(query,details)
conn.commit()
print("Inserted data successfully")
cursor.close()       
conn.close()
kl