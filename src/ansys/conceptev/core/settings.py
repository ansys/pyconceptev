# Copyright (C) 2023 - 2026 Synopsys, Inc. and ANSYS, Inc. All rights reserved.
# SPDX-License-Identifier: MIT
#
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Settings specification and reading."""

import os
from pathlib import Path
import sys
from typing import Annotated, Literal

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

from pydantic import AfterValidator, HttpUrl, SecretStr, WebsocketUrl
from pydantic_settings import BaseSettings, SettingsConfigDict

RESOURCE_DIRECTORY = Path(__file__).parents[0].joinpath("resources")
RELEASE = "v271"
SECRETS_DIR = RESOURCE_DIRECTORY
APP_DATA_PATH = (
    Path(os.path.expandvars("%APPDATA%"))
    if sys.platform == "win32"
    else Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share/"))
)
DEFAULT_CONFIG_PATH = (
    APP_DATA_PATH / "Ansys" / f"{RELEASE}" / "ConceptEV" / "connection_config.json"
)
AWP_ROOT_ENV = "AWP_ROOT" + RELEASE.strip("v")
AWP_ROOT = Path(os.environ.get(AWP_ROOT_ENV, "C:/Program Files/ANSYS Inc"))
DEFAULT_CONCEPTEV_PATH = AWP_ROOT / "motorcad"
DEFAULT_HEADLESS_CONCEPTEV_PATH = DEFAULT_CONCEPTEV_PATH / "resources" / "desktop-api"
HttpUrlString = Annotated[HttpUrl, AfterValidator(str)]
WebSocketUrlString = Annotated[WebsocketUrl, AfterValidator(str)]


class Settings(BaseSettings):
    """Settings."""

    ocm_url: HttpUrlString
    ocm_socket_url: WebSocketUrlString
    conceptev_url: HttpUrlString
    client_id: str
    authority: HttpUrlString
    scope: HttpUrlString
    job_timeout: int
    ssl_cert_file: str | None = None
    # Pre-issued, long-lived Personal Access Token exchanged for a non-interactive access token
    # for CI test automation — unaffected by SSO/MFA on the account. A secret: never logged/repr'd.
    ansys_uat_pat: SecretStr | None = None
    account_name: str | None
    local_config_path: Path | None = DEFAULT_CONFIG_PATH
    local_server_mode: Literal["gui", "headless"] = "gui"
    local_server_path: Path | None = DEFAULT_CONCEPTEV_PATH
    local_server_headless_path: Path | None = DEFAULT_HEADLESS_CONCEPTEV_PATH
    local_server_timeout: float = 60.0
    model_config = SettingsConfigDict(
        env_file=[
            os.environ.get("PYCONCEPTEV_SETTINGS", RESOURCE_DIRECTORY / "config.toml"),
            "./config.toml",
        ],
        secrets_dir=[RESOURCE_DIRECTORY, "."],
        # Tolerate stale/unknown keys in hand-edited config.toml files (e.g. leftover
        # conceptev_username/conceptev_password from before PAT-based auth).
        extra="ignore",
    )


def load_settings(toml_file) -> Settings:
    """Load settings."""
    with open(toml_file, "rb") as f:
        settings_data = tomllib.load(f)
    return Settings.model_validate({k.lower(): v for k, v in settings_data.items()})


settings = Settings()
