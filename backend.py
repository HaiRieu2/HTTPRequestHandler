import socket
import json
import sqlite3
from pathlib import Path
from unittest import result
from database import database
from router import router
from handler import get_std, post_std, put_std, patch_std, delete_std


class socketserver:
    def __init__(self,host='127.0.0.1',port=8080):
        self.host = host
        self.port = port
        self.socketserver=None
        self.db=database()

    def start(self):
        self.socketserver = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.socketserver.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
        self.socketserver.bind((self.host,self.port))
        self.socketserver.listen(5)
        try:
           while True:
            conn, addr = self.socketserver.accept()
            print(f"Connection from {addr}")
            try:
                request = self.recv_full_request(conn)
                if not request:
                    continue   
                
                result = router(self.db,request)

                if isinstance(result, bytes):
                # File tĩnh đã có HTTP headers và body.
                    response = result
                else:
                # API trả về (data, status_code), cần đóng gói thành HTTP response.
                    data, status_code = result
                    response = self.respond(data, status_code)

                conn.sendall(response)


            except Exception as exc:
                print(f"Lỗi xử lý kết nối từ {addr}: {exc}")
                error_result = {"error": "Internal Server Error"}
                error_response = self.respond(error_result, 500)
                try:
                    conn.sendall(error_response)
                except OSError:
                    pass


            finally:
                conn.close()


        finally:
            if self.socketserver:
                self.socketserver.close()

    def recv_full_request(self, conn: socket.socket) -> bytes:
        data = b""
        while b"\r\n\r\n" not in data:
            chunk = conn.recv(4096)
            if not chunk:
                return data
            data += chunk

        header_part, body_part = data.split(b"\r\n\r\n", 1)
        content_length = 0

        for line in header_part.decode("utf-8", errors="replace").split("\r\n"):
            if line.lower().startswith("content-length:"):
                raw_len = line.split(":", 1)[1].strip()
                if raw_len.isdigit():
                    content_length = int(raw_len)
                break

        while len(body_part) < content_length:
            chunk = conn.recv(4096)
            if not chunk:
                break
            body_part += chunk

        return header_part + b"\r\n\r\n" + body_part

    
        
    def respond(self,result,status_code):
        if isinstance(result,dict):
            result=result.copy()
            extra_headers= result.pop("headers",{})
        else :extra_headers={}
        body = json.dumps(result).encode("utf-8")
        status_mes=STATUS_CODE.get(status_code,"Unknow")
        header =(f"HTTP/1.1 {status_code} {status_mes}\r\n"
                 "Content-Type: application/json\r\n"
                 f"Content-Length: {len(body)}\r\n"
                 +"".join(
                     f"{key}:{value}\r\n"
                     for key,value in extra_headers.items()
                 )
                 +"Connection: close\r\n"
                 "\r\n").encode("utf-8")
        return header+body
    
STATUS_CODE = {
    200: "OK",
    201: "Created",
    204: "No Content",

    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",

    500: "Internal Server Error",
    501: "Not Implemented"
}
#CHECK SHARE SERVER NHÉ



def main(): 
    sk = socketserver()
    sk.start()

if __name__ == "__main__":
    main()



