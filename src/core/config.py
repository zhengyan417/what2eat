# /src/core/config.py
from functools import lru_cache
from typing import Literal

from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict 

class Settings(BaseSettings):
    """应用配置(支持PostgreSQL 和 SQLite,含连接池配置)"""
    
    app_name: str = "What to Eat"
    debug: bool = False
    
    # 数据库类型
    db_type: Literal["postgresql", "sqlite"] = "sqlite"
    
    # PostgreSQL 配置
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "postgres"
    db_password: str = "postgres"
    db_name: str = "what2eat"
    
    # 连接池配置(仅 PostgreSQL 有效)
    # 必选参数:中等并发常用
    pool_size: int = 10         # 连接池基础大小
    max_overflow: int = 20      # 连接池最大overflow
    pool_timeout: int = 30      # 获取连接超时时间
    pool_pre_ping: bool = True  # 获取连接时检查连接是否可用
    
    # 可选调优参数(高级场景)
    pool_recycle: int = 3600    # 连接回收时间
    pool_use_lifo: bool = False # 连接池使用LIFO
    echo: bool = False          # 是否打印SQL语句
    
    # SQLite 配置
    sqlite_db_path: str = "./data/what2eat.db"
    
    @computed_field
    @property
    def database_url(self) -> str:
        if self.db_type == "postgresql":
            return f"postgresql://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"
        elif self.db_type == "sqlite":
            return f"{self.sqlite_db_path}"
        else:
            raise ValueError("Invalid db_type")
    
    @computed_field
    @property
    def engine_options(self) -> dict:
        """统一封装engine options,供create_async_engine使用"""
        if self.db_type == "postgresql":
            return {
                "pool_size": self.pool_size,
                "max_overflow": self.max_overflow,
                "pool_timeout": self.pool_timeout,
                "pool_pre_ping": self.pool_pre_ping,
                "pool_recycle": self.pool_recycle,
                "pool_use_lifo": self.pool_use_lifo,
                "echo": self.echo,
            }
        # SQLite 默认配置
        return {"echo": self.echo}
    
    # JWT 配置
    jwt_secret: str = "secret"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
    
@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()