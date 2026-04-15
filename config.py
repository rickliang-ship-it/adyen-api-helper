from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    adyen_api_key: str
    adyen_merchant_account: str
    adyen_environment: str = "test"
    
    @property
    def adyen_base_url(self) -> str:
        if self.adyen_environment == "live":
            return "https://checkout-live.adyen.com/v71"
        return "https://checkout-test.adyen.com/v71"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
