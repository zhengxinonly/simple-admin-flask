layui.use(function () {
  let $ = layui.$;
  let form = layui.form;
  let layer = layui.layer;
  let util = layui.util;
  let rememberMobileKey = "remember_mobile";

  function getRememberedMobile() {
    return localStorage.getItem(rememberMobileKey) || "";
  }

  function setRememberedMobile(mobile) {
    let normalized = (mobile || "").trim();
    if (normalized) {
      localStorage.setItem(rememberMobileKey, normalized);
    } else {
      localStorage.removeItem(rememberMobileKey);
    }
  }

  function initRememberedMobile() {
    let rememberedMobile = getRememberedMobile();
    if (!rememberedMobile) {
      return;
    }

    let loginMobile = $('input[name="mobile"]').not("#reset-cellphone");
    if (loginMobile.length) {
      loginMobile.val(rememberedMobile);
      $('input[name="remember"]').prop("checked", true);
      form.render("checkbox");
    }

    let resetMobile = $("#reset-cellphone");
    if (resetMobile.length) {
      resetMobile.val(rememberedMobile);
    }
  }

  // 普通事件
  util.on("lay-on", {
    // 获取验证码（注册页 + 重置密码页）
    "reg-get-vercode": function () {
      sendSmsCode("#reg-cellphone", "reg-filter");
    },
    "reset-get-vercode": function () {
      sendSmsCode("#reset-cellphone");
    },
  });

  function sendSmsCode(cellphoneSelector, formFilter) {
    let isvalid = form.validate(cellphoneSelector);
    if (isvalid) {
      let mobile;
      if (formFilter) {
        mobile = form.val(formFilter).mobile;
      } else {
        mobile = $(cellphoneSelector).val();
      }
      let smsCode = String(Math.floor(100000 + Math.random() * 900000));
      layer.open({
        type: 1,
        title: "测试验证码",
        closeBtn: 1,
        shadeClose: false,
        area: ["360px", "auto"],
        content:
          '<div style="padding: 18px 20px; line-height: 1.8;">' +
          '<div>手机号：<strong>' +
          mobile +
          "</strong></div>" +
          '<div>验证码：<strong style="font-size: 22px; letter-spacing: 2px; color: #1e9fff;">' +
          smsCode +
          "</strong></div>" +
          '<div style="margin-top: 10px; color: #999;">当前是测试版本，通过弹窗返回验证码，真实项目请对接短信接口。</div>' +
          "</div>",
        btn: ["知道了"],
      });
    }
  }

  // 自定义验证规则
  form.verify({
    // 确认密码
    confirmPassword: function (value, item) {
      let passwordInput = $(item).closest("form").find('input[name="password"]');
      let passwordValue = passwordInput.val();
      if (value !== passwordValue) {
        return "两次密码输入不一致";
      }
    },
  });

  initRememberedMobile();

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
    if (field.remember) {
      setRememberedMobile(field.mobile);
    } else {
      setRememberedMobile("");
    }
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
    if (field.mobile) {
      setRememberedMobile(field.mobile);
      let loginMobile = $('input[name="mobile"]').not("#reset-cellphone");
      if (loginMobile.length) {
        loginMobile.val(field.mobile);
      }
    }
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
