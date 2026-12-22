"""
Student Performance Status Analysis Using Python"""
def students_status(Name,Attendence,fee):
    # status=""
    # fee_status=""
    if Attendence >=75 and fee==0:
        status=" Excellent "
        fee_status=" cleard "
    elif Attendence >=75 and 0 < fee <=20:
        status=" Average "
        fee_status=" Allowed for today's paper only."      
    else:    
        status=" At risk. "
        fee_status=" Not allowed for paper."
    return f"{Name} |Attendence :{Attendence}% |fee:{fee}% |status:{status} |fee_status:{fee_status}"
Student_Info=[
    ("Hamza",76, 20),
    ("Waxiir", 65, 20),
    ("Hassan",65, 29),
    ("Ali",55,10),
    ("Haroon", 76, 0),
    ("Ahmad", 77,14),
    ("Ajmal",67,1),
    ("Amin",88,2)
]
for S_info in Student_Info:
    print(students_status(S_info[0],S_info[1],S_info[2]))
    