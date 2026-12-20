from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    DB_CONNECTION: str
    ALGORITHM: str
    EXP_TIME: int
    SECRET_KEY: str 

settings = Settings()

print("-------**Log: DB_CONNECTION**-------", end="\n\n")
print(settings.DB_CONNECTION, end="\n\n")
print("------------------------------------", end="\n\n")