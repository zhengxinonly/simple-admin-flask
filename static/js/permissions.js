layui.use(function () {
  let treeTable = layui.treeTable;
  let layer = layui.layer;
  let $ = layui.$;
  let form = layui.form;
  let permissionForm = $("#permission-form");
  let permissionUrlItem = permissionForm.find('[name="url"]').closest(".layui-form-item");

  function syncPermissionUrlItem(type) {
    if (type === "path") {
      permissionUrlItem.show();
      return;
    }
    permissionUrlItem.hide();
  }

  treeTable.render({
    elem: "#permission-table",
    url: `${api_path}/permissions/tree-table`,
    headers: getAuthHeaders(),
    request: {
      pageName: "page",
      limitName: "per_page",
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
    toolbar: "#permission-toolbar",
    cols: [
      [
        { type: "checkbox", fixed: "left" },
        { field: "id", title: "ID", width: 80, sort: true, fixed: "left" },
        { field: "name", title: "权限名" },
        { field: "code", title: "权限标识" },
        {
          field: "type",
          title: "类型",
          width: 100,
          templet: (d) => {
            if (d.type === "menu") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius">菜单</button>`;
            } else if (d.type === "path") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius layui-btn-normal">路由</button>`;
            } else if (d.type === "auth") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius layui-bg-purple">权限</button>`;
            }
          },
        },
        { field: "url", title: "访问地址" },
        {
          field: "status",
          title: "状态",
          width: 100,
          templet: (d) => {
            return `<input type="checkbox" name="status" value="${
              d.id
            }" title="启用|禁用" lay-skin="switch" ${
              d.status ? "checked" : ""
            } lay-filter="permission-table-switch-status"/>`;
          },
        },
        {
          fixed: "right",
          title: "操作",
          width: 181,
          toolbar: "#permission-tools",
        },
      ],
    ],
    page: true,
  });

  treeTable.on("toolbar(permission-table)", function (obj) {
    if (obj.event === "permission-toolbar-add") {
      permissionForm[0].reset();
      form.val("permission-form", {
        id: 0,
        type: "menu",
        status: true,
      });
      syncPermissionUrlItem("menu");
      layer.open({
        type: 1,
        shade: false,
        content: permissionForm,
        area: ["50%", "80%"],
      });
      form.render();
    }
  });

  $("form[lay-filter='permission-search-form']").on("reset", function () {
    setTimeout(function () {
      treeTable.reloadData("permission-table", {
        page: {
          curr: 1,
        },
        where: {},
      });
    }, 0);
  });

  treeTable.on("tool(permission-table)", function (obj) {
    let layEvent = obj.event;
    let trData = obj.data;
    let tableId = obj.config.id;
    if (layEvent === "permission-tool-edit") {
      form.val("permission-form", obj.data);
      syncPermissionUrlItem(obj.data.type);
      layer.open({
        type: 1,
        shade: false,
        content: permissionForm,
        area: ["50%", "80%"],
      });
      form.render();
    } else if (layEvent === "permission-tool-del") {
      $.ajax({
        url: `${api_path}/permissions/${obj.data.id}`,
        type: "DELETE",
        contentType: "application/json",
        headers: getAuthHeaders(),
        success: function (res) {
          if (res.code === 200000) {
            treeTable.reloadData("permission-table");
          } else {
            layer.msg(res.msg || "删除失败");
          }
        },
      });
    }
    if (layEvent === "addChild") {
      let data = { id: Date.now(), name: "新节点" };
      treeTable.addNodes(tableId, {
        parentIndex: trData["LAY_DATA_INDEX"],
        index: -1,
        data: data,
      });
    }
  });

  form.on("submit(permission-form-submit)", function (data) {
    let field = data.field;
    field.status = !!field.status;
    let method, url;
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/permissions`;

      if (field.type === "path") {
        if (!/\//.test(field.url)) {
          layer.msg("url 不符合格式");
          return false;
        }
      } else if (field.type === "auth") {
        if (!field.pid || field.pid === "0") {
          layer.msg("权限必须填入父级 id");
          return false;
        }
      }
    } else {
      method = "PUT";
      url = `${api_path}/permissions`;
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
          treeTable.reloadData("permission-table");
        } else {
          layer.msg(res.msg || "提交失败");
        }
      },
    });

    return false;
  });

  form.on("submit(permission-table-search)", function (data) {
    let field = data.field;
    treeTable.reloadData("permission-table", {
      page: {
        curr: 1,
      },
      where: field,
    });
    return false;
  });

  form.on("radio(form-permission-filter)", function (data) {
    let elem = data.elem;
    let value = elem.value;
    syncPermissionUrlItem(value);
  });

  form.on("switch(permission-table-switch-status)", function (obj) {
    let value = this.value;
    $.ajax({
      url: `${api_path}/permissions`,
      type: "PUT",
      contentType: "application/json",
      headers: getAuthHeaders(),
      data: JSON.stringify({ id: value, status: obj.elem.checked }),
      success: function (res) {
        if (res.code !== 200000) {
          layer.msg(res.msg || "更新失败");
          obj.elem.checked = !obj.elem.checked;
          form.render("checkbox");
        }
      },
    });
  });
});
