import argparse
import logging

import uvicorn

from connection_config import ServerConfig
from configurate import load_settings
from web import create_app


def main():
    parser = argparse.ArgumentParser(description="Spustí backend osvětlení kolejiště.")
    parser.add_argument("config_dir", nargs="?", help="Adresář konfigurace. Jinak se použije výběr v backend/config/config.yaml.")
    args = parser.parse_args()
    settings = load_settings(args.config_dir)
    server = ServerConfig.from_mapping(settings["server"])
    logging.basicConfig(level=logging.INFO)
    uvicorn.run(create_app(settings), host=server.host, port=server.port)


if __name__ == "__main__":
    main()
