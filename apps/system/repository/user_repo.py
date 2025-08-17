from sqlalchemy import text

from apps.common.utils.page import Page
from apps.system.extentions import db


class BaseRepo:
    def __init__(self, orm):
        self._orm = orm
        self._init_q = db.select(self._orm)

    def get_by_id(self, _id):
        return self._orm.query.get(_id)

    @staticmethod
    def exec_text_sql(sql):
        return db.session.execute(text(sql))

    @staticmethod
    def exec_search_sql(q):
        return db.session.execute(q)

    def get_query_q(self):
        return self._init_q

    def paginate(self, _q=None, page=None):
        if page is None:
            page = Page()
        q = self._init_q if _q is None else _q
        return db.paginate(q, page=page.page, per_page=page.per_page, error_out=False)


class UserRepo(BaseRepo):
    def find_user_by_mobile(self, mobile):
        q = self._init_q.where(self._orm.mobile == mobile)
        return self.exec_search_sql(q).scalar()


class AreaRepo(BaseRepo):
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


class RoleRepo(BaseRepo):
    pass
