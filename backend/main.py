import argparse
import logging


def main():
    parser = argparse.ArgumentParser(
        usage="%(prog)s config-dir",
        description="Spustí backend osvětlení kolejiště.",
    )
    parser.add_argument("config_dir", metavar="config-dir", nargs="?", help="Cesta k adresáři konfigurace.")
    args = parser.parse_args()
    if args.config_dir is None:
        parser.error("no path to config provided")

    import uvicorn

    from connection_config import ServerConfig
    from configurate import load_settings
    from web import create_app

    settings = load_settings(args.config_dir)
    server = ServerConfig.from_mapping(settings["server"])
    logging.basicConfig(level=logging.INFO)
    uvicorn.run(create_app(settings), host=server.host, port=server.port)


if __name__ == "__main__":
    main()
