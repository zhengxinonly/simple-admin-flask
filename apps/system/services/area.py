from apps.system.repositories import AreaRepository


class AreaService:
    @staticmethod
    def _validate_keyword(
        value: str | None,
        field_name: str,
    ) -> tuple[str | None, str | None]:
        normalized = (value or "").strip()
        if not normalized:
            return None, f"{field_name}不能为空"
        return normalized, None

    @staticmethod
    def _build_options(rows) -> list[dict]:
        return [{"code": item[0], "name": item[1]} for item in rows]

    @classmethod
    def get_provinces(cls) -> list[dict]:
        return cls._build_options(AreaRepository.get_province())

    @classmethod
    def get_cities(cls, province: str | None) -> tuple[list[dict] | None, str | None]:
        province_name, error = cls._validate_keyword(province, "省份名称")
        if error:
            return None, error
        return cls._build_options(AreaRepository.get_city(province_name)), None

    @classmethod
    def get_areas(cls, city: str | None) -> tuple[list[dict] | None, str | None]:
        city_name, error = cls._validate_keyword(city, "城市名称")
        if error:
            return None, error
        return cls._build_options(AreaRepository.get_area(city_name)), None
