layui.use(function () {
  let table = layui.table;
  let form = layui.form;
  let laydate = layui.laydate;
  let tree = layui.tree;
  let layer = layui.layer;
  let $ = layui.$;

  let user_id = -1;

  table.render({
    elem: "#user-table",
    id: "user-table",
    url: `${api_path}/user`,
    headers: getAuthHeaders(),
    request: {
      pageName: "page",
      limitName: "size",
    },
    parseData: function (res) {
      return {
        code: res.code === 200000 ? 0 : res.code,
        msg: res.msg,
        count: res.total || 0,
        data: res.data || [],
      };
    },
    height: "full",
    toolbar: "#user-toolbar",
    cols: [
      [
        { type: "checkbox", fixed: "left" },
        { field: "id", title: "ID", width: 60, sort: true },
        { field: "username", title: "用户名" },
        { field: "mobile", title: "电话号码" },
        { field: "email", title: "邮箱" },
        { field: "create_at", title: "创建时间" },
        {
          field: "",
          title: "操作",
          width: 181,
          toolbar: "#user-tools",
          fixed: "right",
        },
      ],
    ],
    page: true,
  });

  table.on("toolbar(user-table)", function (obj) {
    if (obj.event === "user-toolbar-add") {
      let user_form = $("#user-form");
      user_form[0].reset();
      laydate.render({
        elem: "#user-form-create-at",
        type: "datetime",
        value: new Date(),
        isInitValue: true,
      });
      layer.open({
        type: 1,
        shade: false,
        content: user_form,
        area: ["50%", "80%"],
      });
      form.render(user_form);
    }
  });

  table.on("tool(user-table)", function (obj) {
    if (obj.event === "user-tool-edit") {
      form.val("user-form", obj.data);
      layer.open({
        type: 1,
        shade: false,
        content: $("#user-form"),
        area: ["50%", "80%"],
      });
    } else if (obj.event === "user-tool-del") {
      $.ajax({
        url: `${api_path}/user/${obj.data.id}`,
        type: "DELETE",
        contentType: "application/json",
        headers: getAuthHeaders(),
        success: function (res) {
          if (res.code === 200000) {
            table.reloadData("user-table");
          } else {
            layer.msg(res.msg || "删除失败");
          }
        },
      });
    } else if (obj.event === "user-tool-role") {
      user_id = obj.data["id"];
      $.ajax({
        url: `${api_path}/role/tree_select`,
        type: "get",
        headers: getAuthHeaders(),
        success: function (ret) {
          let data = [];
          $.each(ret.data, function (index, item) {
            data.push({ id: item.value, title: item.label });
          });
          tree.render({
            elem: "#user-role-tree",
            id: "user-role-tree",
            data: data,
            showCheckbox: true,
          });
          // TODO 请求获取当前用户的权限
          $.ajax({
            url: `${api_path}/user/user_role/${user_id}`,
            type: "get",
            headers: getAuthHeaders(),
            success: function (ret) {
              tree.setChecked("user-role-tree", ret.data);
            },
          });
        },
      });
      // 用户授权
      layer.open({
        type: 1,
        title: "用户授权",
        shade: false,
        area: ["500px", "500px"],
        content: $("#user-role-form"),
      });
    }
  });

  // 搜索表单提交
  form.on("submit(user-table-search)", function (data) {
    let field = data.field; // 获得表单字段
    // 执行搜索重载
    table.reload("user-table", {
      page: {
        curr: 1, // 重新从第 1 页开始
      },
      where: field, // 搜索的字段
    });
    return false; // 阻止默认 form 跳转
  });

  // 新增、修改表单提交
  form.on("submit(user-form-submit)", function (data) {
    let field = data.field;
    let method, url;
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/user`;
    } else {
      method = "PUT";
      url = `${api_path}/user`;
    }

    $.ajax({
      url: url,
      type: method,
      contentType: "application/json",
      headers: getAuthHeaders(),
      data: JSON.stringify(field),
      success: function (res) {
        if (res.code === 200000) {
          layer.closeAll();
          table.reloadData("user-table");
        } else {
          layer.msg(res.msg || "提交失败");
        }
      },
    });
    return false;
  });

  function get_id(list_tree_data) {
    if (Array.isArray(list_tree_data)) {
      let ret = [];
      $.each(list_tree_data, function (index, item) {
        if (item?.children) {
          ret.push(...get_id(item.children));
        }
        ret.push(...get_id(item));
      });
      return ret;
    } else {
      return [list_tree_data.id];
    }
  }

  form.on("submit(user-role-submit)", function (data) {
    let param = tree.getChecked("user-role-tree"); // 获取选中节点的数据
    let role_ids = get_id(param);
    $.ajax({
      url: `${api_path}/user/user_role/${user_id}`,
      data: JSON.stringify({ role_ids: role_ids }),
      dataType: "json",
      contentType: "application/json",
      type: "put",
      headers: getAuthHeaders(),
      success: function (ret) {
        if (ret.code === 200000) {
          layer.msg(ret.msg, { icon: 1, time: 1000 }, function () {
            layer.closeAll();
          });
        } else {
          layer.msg(ret.msg || "授权失败", { icon: 2, time: 1000 });
        }
      },
    });
    return false;
  });
});
