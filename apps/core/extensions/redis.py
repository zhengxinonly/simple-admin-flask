from redis import StrictRedis


class RedisStore:
    def __init__(self, app=None):
        self.strict_redis: StrictRedis | None = None

        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        if "REDIS_HOST" not in app.config:
            raise Exception("请先配置 redis 信息")
        self.strict_redis = StrictRedis(
            host=app.config["REDIS_HOST"],
            port=app.config["REDIS_PORT"],
            decode_responses=True,
        )

        setattr(app, "redis_store", self.strict_redis)

        if not hasattr(app, "extensions"):
            app.extensions = {}
        app.extensions["flask-redis"] = self

    def __getattr__(self, name):
        return getattr(self.strict_redis, name)

    def __getitem__(self, name):
        return self.strict_redis[name]

    def __setitem__(self, name, value):
        self.strict_redis[name] = value

    def __delitem__(self, name):
        del self.strict_redis[name]


redis_store = RedisStore()
