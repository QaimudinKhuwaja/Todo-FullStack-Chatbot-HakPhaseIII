import sentry_sdk
import os

def setup_error_monitoring(service_name: str):
    sentry_dsn = os.getenv("SENTRY_DSN")
    if sentry_dsn:
        sentry_sdk.init(
            dsn=sentry_dsn,
            environment=os.getenv("ENVIRONMENT", "development"),
            release=os.getenv("SENTRY_RELEASE", "0.1.0"),
            integrations=[], # Add integrations as needed, e.g., FastAPIIntegration
            traces_sample_rate=1.0,
            profiles_sample_rate=1.0,
            # Set traces_sample_rate to 1.0 to capture 100%
            # of transactions for performance monitoring.
            # We recommend adjusting this value in production.
        )
        sentry_sdk.set_tag("service", service_name)
