import os
from datetime import timedelta


class BaseConfig:
    SECRET_KEY = os.getenv("SECRET_KEY", "simple-admin-flask")

    SQLALCHEMY_DATABASE_URI = ""

    ROOT_PATH = os.path.dirname(os.path.abspath(__file__))

    JWT_TOKEN_LOCATION = ["headers", "cookies"]
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=7)
    # SQLALCHEMY_ECHO = True

    REDIS_HOST = "127.0.0.1"
    REDIS_PORT = 6379

    LOGFILE = "logs/log.log"


class DevelopmentConfig(BaseConfig):
    """开发配置"""

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///simple_admin_flask.cache.db"
        # "mysql+pymysql://root:123456@127.0.0.1:3306/simple_admin_flask"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    DEBUG = True
    LOG_BACKTRACE = True
    LOG_LEVEL = "DEBUG"


class TestingConfig(BaseConfig):
    """测试配置"""

    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:123456@127.0.0.1:3306/simple_admin_flask_test"
    )


class ProductionConfig(BaseConfig):
    """生成环境配置"""

    SQLALCHEMY_DATABASE_URI = ""
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LOG_BACKTRACE = False
    LOG_LEVEL = "INFO"


config = {"dev": DevelopmentConfig, "test": TestingConfig, "prod": ProductionConfig}
