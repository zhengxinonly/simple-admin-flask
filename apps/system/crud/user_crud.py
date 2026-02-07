from sqlalchemy import text

from apps.core.utils.page import Page
from apps.system.extentions import db
from apps.system.orms import AreaORM, RoleORM, UserORM


class ClassProperty:
    """带缓存功能的 ClassProperty，第一次计算后缓存结果"""

    def __init__(self, func):
        self.func = func
        self.__doc__ = getattr(func, "__doc__")

    def __get__(self, obj, owner):
        # 缓存存放在类的 cache_properties 中
        if self.func.__name__ not in owner.cache_properties:
            value = self.func(owner)
            owner.cache_properties[self.func.__name__] = value
        return owner.cache_properties[self.func.__name__]


class BaseCrud:
    _orm = None

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # 为每个子类创建独立的 cache_properties 字典
        cls.cache_properties = {}

    @ClassProperty
    def _init_q(cls):
        return db.select(cls._orm)

    @classmethod
    def get_by_id(cls, _id):
        return cls._orm.query.get(_id)

    @staticmethod
    def exec_text_sql(sql):
        return db.session.execute(text(sql))

    @staticmethod
    def exec_search_sql(q):
        return db.session.execute(q)

    @classmethod
    def get_query_q(cls):
        return cls._init_q

    @classmethod
    def paginate(cls, _q=None, page=None):
        if page is None:
            page = Page()
        q = cls._init_q if _q is None else _q
        return db.paginate(q, page=page.page, per_page=page.per_page, error_out=False)


class UserCrud(BaseCrud):
    _orm = UserORM

    @classmethod
    def find_user_by_mobile(cls, mobile):
        q = cls._init_q.where(cls._orm.mobile == mobile)
        return cls.exec_search_sql(q).scalar()


class AreaCrud(BaseCrud):
    _orm = AreaORM

    @staticmethod
    def get_province():
        sql = "select distinct p_code, p_name from cms_area order by p_code"
        r = db.session.execute(text(sql))
        return r.all()

    @staticmethod
    def get_city(province_name):
        sql = (
            "select distinct c_code,c_name from cms_area "
            "where p_name = :province_name order by c_code"
        )
        r = db.session.execute(text(sql), {"province_name": province_name})
        return r.all()

    @staticmethod
    def get_area(city_name):
        sql = (
            "select distinct cu_code,cu_name from cms_area "
            "where c_name=:city_name order by cu_code"
        )
        r = db.session.execute(text(sql), {"city_name": city_name})
        return r.all()


class RoleCrud(BaseCrud):
    _orm = RoleORM
