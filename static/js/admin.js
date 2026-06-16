// 后端接口地址
const api_path = "/api/v1";

function getAuthHeaders() {
  let token = localStorage.getItem("access_token");
  if (!token) {
    return {};
  }
  return { Authorization: `Bearer ${token}` };
}

// 从 layui tree 组件的选中数据中递归提取 id 列表
function getTreeCheckedIds(listTreeData) {
  if (Array.isArray(listTreeData)) {
    let ret = [];
    $.each(listTreeData, function (index, item) {
      if (item?.children) {
        ret.push(...getTreeCheckedIds(item.children));
      }
      ret.push(...getTreeCheckedIds(item));
    });
    return ret;
  } else {
    return [listTreeData.id];
  }
}

// 表格 parseData 通用函数
function tableParseData(res) {
  return {
    code: res.code === 200000 ? 0 : res.code,
    msg: res.msg,
    count: res.total || 0,
    data: res.data || [],
  };
}

layui.use(function () {
  let $ = layui.$;
  let token = localStorage.getItem("access_token");
  let publicPages = ["/admin/login.html", "/admin/register.html", "/admin/reset_password.html"];

  function isPublicPage() {
    return publicPages.includes(location.pathname);
  }

  function clearAuthStorage() {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
  }

  function redirectToLogin() {
    location.replace("/admin/login.html");
  }

  if (!token && !isPublicPage()) {
    redirectToLogin();
    return;
  }

  $(window).on("pageshow", function () {
    if (!localStorage.getItem("access_token") && !isPublicPage()) {
      redirectToLogin();
    }
  });

  let headerUsername = $("#header-username");
  if (headerUsername.length) {
    $.ajax({
      url: `${api_path}/auth/me`,
      type: "GET",
      headers: getAuthHeaders(),
      success: function (ret) {
        let user = ret || {};
        headerUsername.text(user.username || user.mobile || "用户");
      },
    });
  }

  // 退出登录事件
  $(document).on("click", "#logout", function (event) {
    event.preventDefault();
    clearAuthStorage();
    redirectToLogin();
  });
});
