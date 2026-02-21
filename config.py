from dataclasses import dataclass
from environs import Env


@dataclass
class TgBot:
    token: str
    admin_ids: list[int]
    channel_id: int

@dataclass
class DbConfig:
    host: str
    password: str
    user: str
    database: str
    port: int

@dataclass
class Config:
    tg_bot: TgBot
    db: DbConfig

def load_config(path: str = None) -> Config:
    env = Env()
    env.read_env(path)

    return Config(
        tg_bot=TgBot(
            token=env.str("BOT_TOKEN"),
            admin_ids=list(map(int, env.list("ADMIN_IDS"))),
            channel_id=int(env.str("CHANNEL_ID")),
        ),
        db=DbConfig(
            host=env.str("DB_HOST"),
            password=env.str("DB_PASSWORD"),
            user=env.str("DB_USER"),
            database=env.str("DB_DATABASE"),
            port=env.int("DB_PORT")
        )
    )
