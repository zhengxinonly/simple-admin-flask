layui.use(function () {
  let $ = layui.$;
  let layer = layui.layer;

  function setText(selector, value) {
    $(selector).text(value ?? "-");
  }

  function formatNumber(value) {
    if (value === null || value === undefined) {
      return "-";
    }
    return Number(value).toLocaleString("zh-CN");
  }

  function loadOverview() {
    $(".dash-shell").addClass("is-loading");
    $.ajax({
      url: `${api_path}/dashboard/overview`,
      type: "GET",
      headers: getAuthHeaders(),
      success: function (res) {
        if (res.code !== 200000) {
          layer.msg(res.msg || "加载后台首页失败");
          return;
        }

        let data = res.data || {};
        let stats = data.stats || {};
        let user = data.current_user || {};

        setText("#stat-user-total", formatNumber(stats.user_total));
        setText("#stat-role-total", formatNumber(stats.role_total));
        setText("#stat-department-total", formatNumber(stats.department_total));
        setText("#stat-permission-total", formatNumber(stats.permission_total));

        setText("#module-enabled", `已启用权限 ${formatNumber(stats.enabled_permission_total)}`);
        setText("#module-menu", `菜单权限 ${formatNumber(stats.menu_total)}`);
        setText("#module-route", `路由权限 ${formatNumber(stats.route_total)}`);
        setText("#module-auth", `按钮权限 ${formatNumber(stats.auth_total)}`);

        setText("#user-name", user.username || user.mobile || "未命名用户");
        setText(
          "#user-desc",
          [
            user.mobile ? `手机号：${user.mobile}` : null,
            user.email ? `邮箱：${user.email}` : null,
          ]
            .filter(Boolean)
            .join(" · ") || "暂无账号详情"
        );

        let roleNames = user.role_names || [];
        let permissionCodes = user.permission_codes || [];
        let tags = [
          ...roleNames.slice(0, 4).map((name) => `<span class="module-chip">${name}</span>`),
          `<span class="module-chip">权限码 ${permissionCodes.length}</span>`,
        ];
        $("#user-tags").html(tags.join(""));

        if (user.avatar) {
          $("#user-avatar").attr("src", user.avatar);
        }

        setText("#dash-time", `更新时间：${new Date().toLocaleString("zh-CN")}`);
      },
      complete: function () {
        $(".dash-shell").removeClass("is-loading");
      },
    });
  }

  loadOverview();
});
