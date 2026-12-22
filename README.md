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