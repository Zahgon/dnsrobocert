#!/usr/bin/env python
# -*- encoding: utf-8 -*-
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
import traceback
from typing import Any, cast

from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.types import (
    CertificateIssuerPrivateKeyTypes,
)
from cryptography.hazmat.primitives.serialization import pkcs12

from dnsrobocert.core import config, utils
from dnsrobocert.core.challenge import check_one_challenge, txt_challenge


def main(args: list[str] | None = None) -> int:
    if not args:
        args = sys.argv[1:]

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-t", "--type", choices=["auth", "cleanup", "deploy"], required=True
    )
    parser.add_argument("-c", "--config", required=True)
    parser.add_argument("-l", "--lineage", default="None", required=False)

    parsed_args = parser.parse_args(args)
    dnsrobocert_config = config.load(parsed_args.config)

    if not dnsrobocert_config:
        print(
            f"Error occured while loading the configuration file, aborting the {parsed_args.type} hook.",
            file=sys.stderr,
        )
        return 1

    try:
        globals()[parsed_args.type](dnsrobocert_config, parsed_args.lineage)
    except BaseException as e:
        print(
            f"Error while executing the {parsed_args.type} hook:",
            file=sys.stderr,
        )
        print(e, file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return 1

    return 0


def auth(dnsrobocert_config: dict[str, Any], lineage: str) -> None:
    pass


def cleanup(dnsrobocert_config: dict[str, str], lineage: str) -> None:
    pass


def deploy(dnsrobocert_config: dict[str, Any], _no_lineage: Any) -> None:
    pass


def _pfx_export(certificate: dict[str, Any], lineage_path: str, lineage: str) -> None:
    pass


def _fix_permissions(
    certificate_permissions: dict[str, str], lineage_path: str
) -> None:
    pass


def _autorestart(certificate: dict[str, Any]) -> None:
    pass


def _autocmd(certificate: dict[str, Any]) -> None:
    pass


def _deploy_hook(certificate: dict[str, Any]) -> None:
    pass


if __name__ == "__main__":
    sys.exit(main())
