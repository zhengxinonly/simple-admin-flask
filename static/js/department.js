layui.use(function () {
  let treeTable = layui.treeTable;
  let layer = layui.layer;
  let form = layui.form;
  let $ = layui.$;
  treeTable.render({
    elem: "#department-table",
    id: "department-table",
    url: `${api_path}/departments`,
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
    toolbar: "#department-toolbar",
    cols: [
      [
        { type: "checkbox", fixed: "left" },
        { field: "id", title: "ID", width: 60, sort: true },
        { field: "name", title: "部门名" },
        { field: "leader", title: "管理员" },
        {
          field: "enable",
          title: "状态",
          width: 120,
          templet: (d) => {
            return `<input type="checkbox" name="enable" value="${
              d.id
            }" title="启用|禁用" lay-skin="switch" ${
              d.enable ? "checked" : ""
            } lay-filter="department-table-switch-enable"/>`;
          },
        },
        { field: "sort", title: "排序" },
        { field: "", title: "操作", width: 181, toolbar: "#department-tools" },
      ],
    ],
    page: true,
  });

  treeTable.on("toolbar(department-table)", function (obj) {
    if (obj.event === "department-toolbar-add") {
      let department_form = $("#department-form");
      department_form[0].reset();
      layer.open({
        type: 1,
        shade: false,
        content: department_form,
        area: ["50%", "80%"],
      });
      form.render(department_form);
    }
  });

  $("form[lay-filter='department-search-form']").on("reset", function () {
    setTimeout(function () {
      treeTable.reloadData("department-table", {
        page: {
          curr: 1,
        },
        where: {},
      });
    }, 0);
  });

  treeTable.on("tool(department-table)", function (obj) {
    if (obj.event === "department-tool-edit") {
      form.val("department-form", obj.data);
      layer.open({
        type: 1,
        shade: false,
        content: $("#department-form"),
        area: ["50%", "80%"],
      });
    } else if (obj.event === "department-tool-del") {
      $.ajax({
        url: `${api_path}/departments/${obj.data.id}`,
        type: "DELETE",
        contentType: "application/json",
        headers: getAuthHeaders(),
        success: function (res) {
          if (res.code === 200000) {
            treeTable.reloadData("department-table");
          } else {
            layer.msg(res.msg || "删除失败");
          }
        },
      });
    }
  });

  form.on("submit(department-form-submit)", function (data) {
    let field = data.field;

    data.field.enable = data.field.enable === "on";
    let method, url;
    if (field.pid === "") {
      field.pid = null;
    }
    if (field.id == 0) {
      field.id = null;
      method = "POST";
      url = `${api_path}/departments`;
    } else {
      method = "PUT";
      url = `${api_path}/departments`;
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
          treeTable.reloadData("department-table");
        } else {
          layer.msg(res.msg || "提交失败");
        }
      },
    });
    return false;
  });

  form.on("submit(department-table-search)", function (data) {
    let field = data.field;
    treeTable.reloadData("department-table", {
      page: {
        curr: 1,
      },
      where: field,
    });
    return false;
  });

  form.on("switch(department-table-switch-enable)", function (obj) {
    let deptId = this.value;
    $.ajax({
      url: `${api_path}/departments`,
      type: "PUT",
      contentType: "application/json",
      headers: getAuthHeaders(),
      data: JSON.stringify({ id: deptId, enable: obj.elem.checked }),
      success: function (res) {
        if (res.code === 200000) {
          let statusText = obj.elem.checked ? "启用" : "禁用";
          layer.msg(res.msg || `状态已${statusText}`);
        } else {
          layer.msg(res.msg || "更新失败");
          obj.elem.checked = !obj.elem.checked;
          form.render("checkbox");
        }
      },
    });
  });
});
