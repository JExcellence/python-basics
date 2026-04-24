"""Configuration management for MyProject."""

from pydantic import BaseModel, Field


class Settings(BaseModel):
    """Application settings with validation.

    Attributes:
        app_name: Name of the application.
        version: Application version.
        debug: Whether debug mode is enabled.
        batch_size: Default batch size for processing.
    """

    app_name: str = Field(default="MyProject", description="Application name")
    version: str = Field(default="0.1.0", description="Application version")
    debug: bool = Field(default=False, description="Enable debug mode")
    batch_size: int = Field(
        default=100,
        ge=1,
        description="Default batch size for data processing",
    )

    class Config:
        """Pydantic configuration."""

        validate_assignment = True

    def get_summary(self) -> str:
        """Get a summary of current settings.

        Returns:
            String representation of settings.
        """
        return (
            f"{self.app_name} v{self.version} "
            f"(debug={self.debug}, batch_size={self.batch_size})"
        )
