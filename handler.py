import json

def get_std(db,path):
        if path == "/api/students":
            a = db.getall()
            return a, 200
        elif path.startswith("/api/student/"):  

            
            #std_id =int(path.split("/")[-1])

            #ĐOẠN CODE LỖ HỔNG SQLI
            std_id =(path.split("/")[-1])


            student = db.get_id(std_id)

            if student is None:
                return{"Error":"Not Found"},404
            return student,200

        return{"Error":"Not Found"},404
        
def post_std(db,path,body):
    data = json.loads(body)
    if "name" not in data or "age" not in data:
        return {"error": "Missing name or age"},400

    student = db.create(data["name"],data["age"])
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