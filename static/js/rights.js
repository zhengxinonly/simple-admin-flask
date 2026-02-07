layui.use(function () {
  let treeTable = layui.treeTable;
  let layer = layui.layer;
  let $ = layui.$;
  let form = layui.form;

  treeTable.render({
    elem: "#rights-table",
    url: `${api_path}/rights/treetable`,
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
    toolbar: "#rights-toolbar",
    cols: [
      [
        { type: "checkbox", fixed: "left" },
        { field: "id", title: "ID", width: 80, sort: true, fixed: "left" },
        { field: "name", title: "权限名", width: 150 },
        { field: "code", title: "权限标识", width: 150 },
        {
          field: "type",
          title: "类型",
          width: 100,
          templet: (d) => {
            if (d.type === "menu") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius">菜单</button>`;
            } else if (d.type === "path") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius layui-btn-normal">路径</button>`;
            } else if (d.type === "auth") {
              return `<button type="button" class="layui-btn layui-btn-sm layui-btn-radius layui-bg-purple">权限</button>`;
            }
          },
        },
        { field: "url", title: "访问地址", width: 200 },
        // {field: "pid", title: "父节点 id"},
        {
          field: "status",
          title: "状态",
          width: 100,
          templet: (d) => {
            return `<input type="checkbox" name="status" value="${
              d.id
            }" title="启用|禁用" lay-skin="switch" ${
              d.status ? "checked" : ""
            } lay-filter="rights-table-switch-status"/>`;
          },
        },
        {
          fixed: "right",
          title: "操作",
          width: 120,
          // align: "center",
          toolbar: "#rights-tools",
        },
      ],
    ],
    page: true,
  });
  // 表头工具栏工具事件
  treeTable.on("toolbar(rights-table)", function (obj) {
    let config = obj.config;
    let tableId = config.id;
    let status = treeTable.checkStatus(tableId);
    if (obj.event === "rights-toolbar-add") {
      let rights_form = $("#rights-form");
      rights_form[0].reset();
      layer.open({
        type: 1,
        shade: false,
        content: rights_form,
        area: ["50%", "80%"],
      });
      form.render(rights_form);
    }
  });

  // 单元格工具事件
  treeTable.on("tool(rights-table)", function (obj) {
    let layEvent = obj.event; // 获得 lay-event 对应的值
    let trElem = obj.tr;
    let trData = obj.data;
    let tableId = obj.config.id;
    if (layEvent === "rights-tool-edit") {
      form.val("rights-form", obj.data);
      layer.open({
        type: 1,
        shade: false,
        content: $("#rights-form"),
        area: ["50%", "80%"],
      });
    } else if (layEvent === "rights-tool-del") {
      $.ajax({
        url: `${api_path}/rights/${obj.data.id}`,
        type: "DELETE",
        contentType: "application/json",
        headers: getAuthHeaders(),
        success: function (res) {
          if (res.code === 200000) {
            treeTable.reloadData("rights-table");
          } else {
            layer.msg(res.msg || "删除失败");
          }
        },
      });
    }
    // 创建新节点
    if (layEvent === "addChild") {
      let data = { id: Date.now(), name: "新节点" };
      let newNode2 = treeTable.addNodes(tableId, {
        parentIndex: trData["LAY_DATA_INDEX"],
        index: -1,
        data: data,
      });
    }
  });

  // 提交事件
  form.on("submit(rights-form-submit)", function (data) {
    let field = data.field;
    field.status = !!field.status;
    let method, url;
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/rights`;

      if (field.type === "path") {
        if (!/\//.test(field.url)) {
          layer.msg("url 不符合格式");
          return false;
        }
      } else if (field.type === "auth") {
        console.log(field.pid);
        if (!field.pid || field.pid === "0") {
          layer.msg("权限必须填入父级 id");
          return false;
        }
      }
    } else {
      method = "PUT";
      url = `${api_path}/rights`;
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
          treeTable.reloadData("rights-table");
        } else {
          layer.msg(res.msg || "提交失败");
        }
      },
    });

    return false;
  });

  // form 表单切换
  form.on("radio(form-rights-filter)", function (data) {
    let elem = data.elem;
    let value = elem.value;

    switch (value) {
      case "menu":
        $('[name="url"]').parent().parent().hide();
        break;
      case "path":
        $('[name="url"]').parent().parent().show();
        break;
      case "auth":
        $('[name="url"]').parent().parent().hide();
        break;
    }
  });

  // 监听表格单元格事件
  form.on("switch(rights-table-switch-status)", function (obj) {
    let value = this.value;
    let name = this.name;
    console.log(obj);
    $.ajax({
      url: `${api_path}/rights/status/${value}`,
      type: "PUT",
      contentType: "application/json",
      headers: getAuthHeaders(),
      data: JSON.stringify({ status: obj.elem.checked }),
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
