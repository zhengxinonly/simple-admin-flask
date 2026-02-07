layui.use(function () {
  let $ = layui.$;
  let form = layui.form;
  let layer = layui.layer;
  let util = layui.util;

  // 普通事件
  util.on("lay-on", {
    // 获取验证码
    "reg-get-vercode": function (othis) {
      let isvalid = form.validate("#reg-cellphone"); // 主动触发验证，v2.7.0 新增
      // 验证通过
      if (isvalid) {
        let data = form.val("reg-filter");
        $.get({
          url: `${api_path}/auth/sms_code`,
          method: "GET",
          data: { mobile: data.mobile },
          success: function (ret) {
            if (ret.code === 200000) {
              layer.msg(ret.msg, { icon: 1 });
            } else {
              layer.msg(ret.msg, { icon: 2 });
            }
          },
        });
      }
    },
  });

  // 自定义验证规则
  form.verify({
    // 确认密码
    confirmPassword: function (value, item) {
      let passwordValue = $("#reg-password").val();
      if (value !== passwordValue) {
        return "两次密码输入不一致";
      }
    },
  });

  // 注册提交事件
  form.on("submit(reg-submit)", function (data) {
    let field = data.field; // 获取表单字段值

    // 是否勾选同意
    if (!field.agreement) {
      layer.msg("您必须勾选同意用户协议才能注册");
      return false;
    }

    $.ajax({
      url: `${api_path}/auth/signup`,
      type: "POST",
      contentType: "application/json",
      data: JSON.stringify({
        mobile: field.mobile,
        password: field.password,
      }),
      success: function (ret) {
        if (ret.code === 200000) {
          layer.msg(ret.msg, { icon: 1 });
          setTimeout(function () {
            location.href = "/admin/login.html";
          }, 2000);
        } else {
          layer.msg(ret.msg, { icon: 2 });
        }
      },
    });

    return false;
  });

  // 登录提交事件
  form.on("submit(login-submit)", function (data) {
    let field = data.field;
    $.ajax({
      url: `${api_path}/auth/login`,
      type: "POST",
      contentType: "application/json",
      data: JSON.stringify(field),
      success: function (ret) {
        if (ret.code === 200000) {
          layer.msg(ret.msg, { icon: 1 });
          let accessToken = ret.data.access_token || "";
          if (accessToken.startsWith("Bearer ")) {
            accessToken = accessToken.slice(7);
          }
          localStorage.setItem("access_token", accessToken);
          localStorage.setItem("refresh_token", ret.data.refresh_token);
          setTimeout(function () {
            location.href = "/admin/";
          }, 2000);
        } else {
          layer.msg(ret.msg, { icon: 2 });
        }
      },
    });

    return false;
  });

  // 重置密码
  form.on("submit(reset-submit)", function (data) {
    let field = data.field;
    $.ajax({
      url: `${api_path}/auth/reset_password`,
      type: "POST",
      contentType: "application/json",
      data: JSON.stringify({
        mobile: field.mobile,
        code: field.code,
        password: field.password,
      }),
      success: function (ret) {
        if (ret.code === 200000) {
          layer.msg(ret.msg, { icon: 1 });
          setTimeout(function () {
            location.href = "/admin/login.html";
          }, 2000);
        } else {
          layer.msg(ret.msg, { icon: 2 });
        }
      },
    });
    return false;
  });
});
