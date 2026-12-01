// Trang đăng nhập: gửi username/password dưới dạng JSON tới POST /.
const loginForm = document.querySelector("#login-form");

if (loginForm) {
  const loginButton = document.querySelector("#login-button");
  const loginMessage = document.querySelector("#login-message");

  loginForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const username = document.querySelector("#username").value.trim();
    const password = document.querySelector("#password").value;

    loginButton.disabled = true;
    loginMessage.textContent = "Đang đăng nhập...";

    try {
      const response = await fetch("/", {
        method: "POST",
        credentials: "same-origin",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password })
      });

      const result = await response.text();

      if (!response.ok) {
        loginMessage.textContent = result.error || "Đăng nhập thất bại.";
        return;
      }

      // Trình duyệt tự lưu Set-Cookie trong response; điều hướng sẽ tạo GET / mới.
      window.location.assign("/");
    } catch (error) {
      loginMessage.textContent = `Không kết nối được server: ${error.message}`;
    } finally {
      loginButton.disabled = false;
    }
  });
}

// Trang index: chỉ gắn sự kiện khi phần tử request tồn tại.
const methodInput = document.querySelector("#method");
const pathInput = document.querySelector("#path");
const bodyInput = document.querySelector("#body");
const responseBox = document.querySelector("#response");
const sendButton = document.querySelector("#send");

if (sendButton && methodInput && pathInput && bodyInput && responseBox) {
  sendButton.addEventListener("click", async () => {
    const method = methodInput.value;
    let path = pathInput.value.trim();
    const body = bodyInput.value.trim();

    if (!path) {
      responseBox.textContent = "Lỗi: Vui lòng nhập path.";
      return;
    }

    if (!path.startsWith("/")) path = `/${path}`;

    const options = {
      method,
      credentials: "same-origin"
    };

    if (method !== "GET" && body) {
      options.headers = { "Content-Type": "application/json" };
      options.body = body;
    }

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
        `${responseHeaders}\n\n${responseBody}`;
    } catch (error) {
      responseBox.textContent =
        `Không gửi được request. Kiểm tra Python server đang chạy.\n\n${error}`;
    } finally {
      sendButton.disabled = false;
    }
  });
}
