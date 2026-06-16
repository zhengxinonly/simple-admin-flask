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
    url: `${api_path}/users`,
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

  $("form[lay-filter='user-search-form']").on("reset", function () {
    setTimeout(function () {
      table.reload("user-table", {
        page: {
          curr: 1,
        },
        where: {},
      });
    }, 0);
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
        url: `${api_path}/users/${obj.data.id}`,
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
        url: `${api_path}/roles/tree-select`,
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
          $.ajax({
            url: `${api_path}/users/${user_id}/roles`,
            type: "get",
            headers: getAuthHeaders(),
            success: function (ret) {
              tree.setChecked("user-role-tree", ret.data);
            },
          });
        },
      });
      layer.open({
        type: 1,
        title: "用户授权",
        shade: false,
        area: ["500px", "500px"],
        content: $("#user-role-form"),
      });
    }
  });

  form.on("submit(user-table-search)", function (data) {
    let field = data.field;
    table.reload("user-table", {
      page: {
        curr: 1,
      },
      where: field,
    });
    return false;
  });

  form.on("submit(user-form-submit)", function (data) {
    let field = data.field;
    let method, url;
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/users`;
    } else {
      method = "PUT";
      url = `${api_path}/users`;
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
    let param = tree.getChecked("user-role-tree");
    let role_ids = get_id(param);
    $.ajax({
      url: `${api_path}/users/${user_id}/roles`,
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
