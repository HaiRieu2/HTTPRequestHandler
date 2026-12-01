from handler import patch_std,post_std,get_std,delete_std,put_std,post_login
from pathlib import Path
from urllib.parse import unquote
BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

def serve_static_file(filename: str, content_type: str) -> bytes:
    file_path = FRONTEND_DIR / filename
    if not file_path.exists() or not file_path.is_file():

        status_mes = "Not Found"
        body = f"Khong tim thay file:{filename}".encode("utf-8")
        header = (f"HTTP/1.1 404 {status_mes}\r\n"
                "Content-type: text/plain; charset=utf-8\r\n"
                f"Content-Length: {len(body)}\r\n"
                "Connection :close\r\n\r\n").encode("utf-8")
        return header + body


    content = file_path.read_bytes()
    header = (
                f"HTTP/1.1 200 OK\r\n"
                f"Content-Type: {content_type}\r\n"
                f"Content-Length: {len(content)}\r\n"
                f"Connection: close\r\n\r\n").encode("utf-8")
    return header + content
def parser(request):
    if b"\r\n\r\n" in request:
        header, body =request.split(b"\r\n\r\n",1)
    else :
        header,body =request,b""
    header = header.decode("utf-8")
    
    lines = header.split("\r\n")
    request_line=lines[0].split()
    
    method = request_line[0].upper() if len(request_line) >= 1 else "GET"
    path =request_line[1]if len(request_line) >= 2 else "/"
    version =request_line[2] if len(request_line) >= 3 else "HTTP/1.1"
    body=body

    headers={}

    for line in lines[1:]:
        if":" in line:
            key,value = line.split(":",1)
            headers[key.strip().lower()]= value.strip()
    return method,path,version,headers,body 


def get_cookie(headers, cookie_name):
    cookie_header = headers.get("cookie","")
    for item in cookie_header.split(";"):
        if "=" in item:
            key,value =item.strip().split("=",1)
            if key.strip()==cookie_name:
                return value.strip()
    return None

def authenticate(db,headers):
    token = get_cookie(headers,"session_id")
    if not token:
        return None
    user = db.get_user_by_session(token)
    return user

def router(db,request):

        method,path,version,headers,body = parser(request)
        #print(f"Method: {method}, Path: {path}, Version: {version}, Body: {body}")

    #ĐOẠN CODE LỖ HỔNG SQLI
            #clean_path = unquote(path.split("?", 1)[0])
        clean_path = path.split("?", 1)[0]
        if isinstance(body,bytes):
            body = body.decode("utf-8") 
    
        

        
        if method =="GET" and path =="/app.js":
            return serve_static_file("app.js", "application/javascript; charset=utf-8")
        if method =="GET" and path == "/style.css":
            return serve_static_file("style.css", "text/css; charset=utf-8")
        #tạm
        
                                 

        if clean_path == "/": #POST / + body/json
            if method == "GET":
                user = authenticate(db,headers)
                filename= "index.html" if user else "login.html"  
                return serve_static_file(filename,"text/html;charset=utf-8")                      
                        #return post_login(db,clean_path,body)
            if method =="POST" :
                return post_login(db,path,body)
            return {"error": "Method Not Allowed"},405
        
        # yêu cầu đăng nhập
        

        user = authenticate(db,headers)

        if user is None:
            return {"error": "Unauthorized"},401
        
        
       

        
        
        if clean_path == "/api/students":
            if method == "GET":
                return get_std(db,clean_path)


        elif clean_path.startswith("/api/student/"):
            if method == "GET":
                return get_std(db,clean_path)
            elif method == "PUT":
                return put_std(db,clean_path,body)
            elif method == "PATCH":
                return patch_std(db,clean_path,body)
            elif method == "DELETE":
                return delete_std(db,clean_path,body)
            elif method == "POST":
                return post_std(db,clean_path,body)
            else:
                return{"error":"Method Not Allowed"},405
        return{"Error":"Not Found"},404
        