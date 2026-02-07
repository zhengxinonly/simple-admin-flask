// 后端接口地址
const api_path = "/api/v1";

function getAuthHeaders() {
  let token = localStorage.getItem("access_token");
  if (!token) {
    return {};
  }
  return { Authorization: `Bearer ${token}` };
}

layui.use(function () {
  let $ = layui.$;
  // 退出登录事件
  $("#logout").click(function () {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    location.href = "/logout";
  });
});
