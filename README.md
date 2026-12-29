# FastApi_task_management

request body --{
    "title" : "learn fastapi",
    "description":"understanding api dev",
    "priority":1,
    "completed":false
}

response body -- {
    "id":1, 
  "title" : "learn fastapi",
    "description":"understanding api dev",
    "priority":1,
    "completed":false


}

students table
student_id - primary key(unique id and not null)
student_name - not null(not be an unique)
student_dept_id - foreign key(connects two or more table )
date_join - default (date_now)
current_year-default(year_now)
email - unique key(can be null)
passed_out - check(true or false)


dpt table
dpt id -primary
dept name - name 


orm --- object relation mapping
sqlalchemy
postgresql://postgres:password@localhost:5432/mydb

DDL--Definition(define structure of database ) -- create,alter,drop,truncate
DML--Manipulation(change the data ) -- insert,update,delete
DQL--query--select (read)
DCL--control (permission) grant,revoke
TCL--trsansaction(commit,savepoint,rollback)

psycopg2-binary
sqlalchemy
python-dotenv
pip freeze check the libraries
pip freeze > requirements.txt
pip install -r requirements.txt

select * from tasks
select * from tasks where id = ?;



fastapi- modern framework to develop apis,swagger ui 
crud - create read update and delete  get post put delete
models.py == create table using base== this is table 
schema == helps to validate the data --> field 
routers -
db --orm == object relational mapping python to sql query