from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "LLM Sonar"
    database_url: str = "sqlite:///./llm_sonar.db"
    sandbox_image: str = "llm-sonar-sandbox:latest"
    default_timeout_seconds: int = 10
    default_memory_limit_mb: int = 256
    use_docker_sandbox: bool = False
    allow_unsafe_local_runner: bool = True
    dataset_export_dir: str = "./exports"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="LLM_SONAR_")


settings = Settings()
