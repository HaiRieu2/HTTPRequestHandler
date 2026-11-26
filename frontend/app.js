const methodInput = document.querySelector("#method");
const pathInput = document.querySelector("#path");
const bodyInput = document.querySelector("#body");
const responseBox = document.querySelector("#response");
const sendButton = document.querySelector("#send");

sendButton.addEventListener("click", async () => {
    const method = methodInput.value;
    let path = pathInput.value.trim();
    const body = bodyInput.value.trim();

    if (!path) {
        responseBox.textContent = "Lỗi: Vui lòng nhập path.";
        return;
    }

    if (!path.startsWith("/")) {
        path = "/" + path;
    }

    const options = { method };

    // Gửi JSON body với các method có thể mang body.
    if (method !== "GET" && body) {
        options.headers = { "Content-Type": "application/json" };
        options.body = body;
    }
    //Ví dụ:
    //{
    //method: "POST",
    //headers: { "Content-Type": "application/json" },
    //body: '{"name":"An","class":"CNTT1"}'
    //}

    sendButton.disabled = true;
    responseBox.textContent = "Đang gửi request...";

    try {
        const response = await fetch(path, options); 
        const responseBody = await response.text();
        const responseHeaders = [...response.headers.entries()]
        .map(([name, value]) => `${name}: ${value}`)
        .join("\n");

        responseBox.textContent =
        `HTTP/1.1 ${response.status} ${response.statusText}\n` +
        `${responseHeaders}\n\n` +
        responseBody;
    } catch (error) {
        responseBox.textContent =
        `Không gửi được request. Kiểm tra Python server đang chạy.\n\n${error}`;
    } finally {
        sendButton.disabled = false;
    }
});
