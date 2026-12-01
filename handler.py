import json

def post_login(db,path,body): #{username:,password:}
    data =json.loads(body)
    username = data.get("username")
    pwd = data.get("password")
    
    if not username or not pwd :
        return {"error": "Missing username or password"},400
    user=db.get_user(username)
    if user is None or not db.verify_pwd(pwd,user["password_hash"]):
        return {"error": "Invalid username or password"},401
    token=db.create_session(user["id"])
 
    
    header =(
            f"HTTP/1.1 200 OK\r\n"
            f"Content-Type: text/html; charset=utf-8\r\n"
            f"Set-Cookie: session_id={token}; HttpOnly; SameSite=Lax; Path=/; Max-Age=1800\r\n"
            f"Connection: close\r\n\r\n").encode("utf-8")
    return header 






    """return {"message":"Login sucessful",
            "user":{"id": user["id"],
                    "username":user["username"]},
                    
        "headers":
        {"set-cookie": (f"session_id ={token};"
        "HttpOnly; SameSite=Lax; Path=/; Max-Age=1800")}}"""


def get_std(db,path):
        if path == "/api/students":
            a = db.getall()
            return a, 200
        elif path.startswith("/api/student/"):  

            
            #std_id =int(path.split("/")[-1])

            #ĐOẠN CODE LỖ HỔNG SQLI
            std_id = int(path.split("/")[-1])


            student = db.get_id(std_id)

            if student is None:
                return{"Error":"Not Found"},404
            return student,200

        return{"Error":"Not Found"},404
        
def post_std(db,path,body):
    data = json.loads(body)
    if "id" not in data or"name" not in data or "age" not in data:
        return {"error": "Missing name or age or id"},400

    student = db.create(data["name"],data["age"],data["id"])
    return student,201
        
def put_std(db,path,body):
    std_id = int(path.split("/")[-1])
    data = json.loads(body)
    if "name" not in data or "age" not in data:
        return{"error":"Missing name or age"},400

                
    up =db.update(std_id,data["name"],data["age"])

    if not up:
        return {"error":"Student not found"},404
            
    return up,200
        
def patch_std(db,path,body):

    std_id=int(path.split("/")[-1])
    data=json.loads(body)
    up =db.patch(std_id,data)
    
    if not up:
        return {"error":"Student Not Found"},404
      
    return up,200

def delete_std(db,path,body):
    std_id=int(path.split("/")[-1])
    dele=db.delete(std_id)


    if not dele:
        return{"error":"Student Not Found"},404
    
    return {"message":"Deleted successfully"},200 