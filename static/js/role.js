layui.use(function () {
  let table = layui.table;
  let form = layui.form;
  let layer = layui.layer;
  let tree = layui.tree;
  let $ = layui.$;

  let user_id = -1;
  let role_id = -1;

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

  table.render({
    elem: "#role-table",
    id: "role-table",
    url: `${api_path}/role`,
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
    toolbar: "#role-toolbar",
    cols: [
      [
        { type: "checkbox", fixed: "left" },
        { field: "id", title: "ID", width: 60, sort: true },
        { field: "name", title: "角色名" },
        { field: "desc", title: "角色描述" },
        { field: "code", title: "角色标识" },
        // { field: "permission_ids", title: "权限列表", width: 100 },
        {
          field: "",
          title: "操作",
          width: 181,
          toolbar: "#role-tools",
          fixed: "right",
        },
      ],
    ],
    page: true,
  });

  table.on("toolbar(role-table)", function (obj) {
    console.log(obj);
    if (obj.event === "role-toolbar-add") {
      let role_form = $("#role-form");
      role_form[0].reset();
      layer.open({
        type: 1,
        shade: false,
        content: role_form,
        area: ["50%", "80%"],
      });
      form.render(role_form);
    }
  });

  table.on("tool(role-table)", function (obj) {
    if (obj.event === "role-tool-edit") {
      form.val("role-form", obj.data);
      layer.open({
        type: 1,
        shade: false,
        content: $("#role-form"),
        area: ["50%", "80%"],
      });
    } else if (obj.event === "role-tool-del") {
      $.ajax({
        url: `${api_path}/role/${obj.data.id}`,
        type: "DELETE",
        contentType: "application/json",
        headers: getAuthHeaders(),
        success: function (res) {
          if (res.code === 200000) {
            table.reloadData("role-table");
          } else {
            layer.msg(res.msg || "删除失败");
          }
        },
      });
    } else if (obj.event === "role-tool-rights") {
      //  角色授权 role-tool-detail
      role_id = obj.data["id"];
      $.ajax({
        url: `${api_path}/rights/tree`,
        type: "get",
        headers: getAuthHeaders(),
        success: function (ret) {
          // 渲染组件数据
          function toTreeData(list) {
            return (list || []).map(function (item) {
              return {
                id: item.id,
                title: item.label,
                children: toTreeData(item.children),
              };
            });
          }
          tree.render({
            elem: "#role-rights-tree",
            id: "role-rights-tree",
            data: toTreeData(ret.data),
            showCheckbox: true,
          });
          // 获取需要授权角色的权限数据
          $.ajax({
            url: `${api_path}/role/role_rights/${role_id}`,
            type: "get",
            headers: getAuthHeaders(),
            success: function (ret) {
              tree.setChecked("role-rights-tree", ret.data);
            },
          });
        },
      });

      layer.open({
        type: 1,
        title: "授权",
        shade: false,
        area: ["500px", "500px"],
        content: $("#role-rights-form"),
      });
    }
  });

  form.on("submit(role-form-submit)", function (data) {
    let field = data.field;
    let method, url;
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/role`;
    } else {
      method = "PUT";
      url = `${api_path}/role`;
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
          table.reloadData("role-table");
        } else {
          layer.msg(res.msg || "提交失败");
        }
      },
    });
    return false;
  });

  form.on("submit(role-rights-submit)", function (data) {
    let param = tree.getChecked("role-rights-tree"); // 获取选中节点的数据
    let rights_ids = get_id(param);
    $.ajax({
      url: `${api_path}/role/role_rights/${role_id}`,
      data: JSON.stringify({ rights_ids: rights_ids }),
      dataType: "json",
      contentType: "application/json",
      type: "put",
      headers: getAuthHeaders(),
      success: function (result) {
        if (result.code === 200000) {
          layer.msg(result.msg, { icon: 1, time: 1000 }, function () {
            layer.closeAll();
          });
        } else {
          layer.msg(result.msg || "授权失败", { icon: 2, time: 1000 });
        }
      },
    });
    return false;
  });
});
