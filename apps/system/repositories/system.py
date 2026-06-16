from sqlalchemy import text

from apps.core.extensions import db
from apps.core.utils.page import Page
from apps.system.models import AreaORM, RoleORM, UserORM


class BaseRepository:
    _orm = None

    @classmethod
    def query(cls):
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
        return cls.query()

    @classmethod
    def paginate(cls, _q=None, page=None):
        if page is None:
            page = Page()
        q = cls.query() if _q is None else _q
        return db.paginate(q, page=page.page, per_page=page.per_page, error_out=False)


class UserRepository(BaseRepository):
    _orm = UserORM

    @classmethod
    def find_user_by_mobile(cls, mobile):
        q = cls.query().where(cls._orm.mobile == mobile)
        return cls.exec_search_sql(q).scalar()


class AreaRepository(BaseRepository):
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


class RoleRepository(BaseRepository):
    _orm = RoleORM
