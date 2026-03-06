from pydantic import SecretStr
from sqlalchemy import TEXT, Dialect, TypeDecorator


class SecretStrType(TypeDecorator):
    impl = TEXT

    def process_bind_param(self, value: SecretStr, dialect: Dialect) -> str:  # ty: ignore[invalid-method-override]
        return value.get_secret_value()

    def process_result_value(self, value: str, dialect: Dialect) -> SecretStr:  # ty: ignore[invalid-method-override]
        return SecretStr(value)
