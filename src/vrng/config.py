import json
import pathlib
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    buttons: tuple[int, ...]
    color_yes: str
    color_no: str
    left: int
    top: int


def get_config_path() -> pathlib.Path:
    """Return the configuration path."""
    if getattr(sys, "frozen", False):
        external_config = pathlib.Path(sys.executable).parent / "config.json"

        if external_config.exists():
            return external_config

        return pathlib.Path(sys._MEIPASS) / "assets" / "config.json"

    return pathlib.Path(__file__).resolve().parents[2] / "assets" / "config.json"


def load_config() -> AppConfig:
    """Load and validate application configuration."""
    config_path = get_config_path()

    try:
        with config_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as error:
        raise RuntimeError(
            f"Configuration file not found: {config_path}"
        ) from error
    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Invalid JSON configuration: {config_path}"
        ) from error

    try:
        buttons = data["buttons"]
        colors = data["colors"]
        location = data.get("location", {})

        if not isinstance(buttons, list) or not buttons:
            raise ValueError("buttons must be a non-empty list")

        if any(
            isinstance(value, bool)
            or not isinstance(value, int)
            or not 1 <= value <= 100
            for value in buttons
        ):
            raise ValueError("buttons must contain integers between 1 and 100")

        if len(set(buttons)) != len(buttons):
            raise ValueError("buttons must not contain duplicates")

        color_yes = colors["yes"]
        color_no = colors["no"]

        for color in (color_yes, color_no):
            if (
                not isinstance(color, str)
                or len(color) != 7
                or not color.startswith("#")
            ):
                raise ValueError(f"Invalid color: {color}")

            try:
                int(color[1:], 16)
            except ValueError as error:
                raise ValueError(f"Invalid color: {color}") from error

        left = location.get("left", 0)
        top = location.get("top", 0)

        if any(
            isinstance(value, bool) or not isinstance(value, int)
            for value in (left, top)
        ):
            raise ValueError("Window coordinates must be integers")

        return AppConfig(
            buttons=tuple(buttons),
            color_yes=color_yes,
            color_no=color_no,
            left=left,
            top=top,
        )

    except (KeyError, TypeError) as error:
        raise RuntimeError(
            f"Invalid configuration structure: {config_path}"
        ) from error
    except ValueError as error:
        raise RuntimeError(
            f"Invalid configuration values: {error}"
        ) from error
