from apps.system.extentions import redis_store


class RedisBaseRepo:
    def __init__(self, sign):
        self._sign = sign


class CacheRepo(RedisBaseRepo):
    def set(self, mac):
        redis_store.strict_redis.set(self._sign.format(mac), 1, ex=60)

    def get(self, mac):
        redis_store.strict_redis.get(self._sign.format(mac))

    def clear(self, mac):
        redis_store.strict_redis.delete(self._sign.format(mac))


cache_repo = CacheRepo("checked_")
