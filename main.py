from config import load_config
from ptz import create_ptz_client
from input.keyboard_controller import KeyboardController


def main():
    cfg = load_config()
    ptz_client = create_ptz_client(cfg)
    keyboard_ctrl = KeyboardController(ptz_client, cfg)
    keyboard_ctrl.start()


if __name__ == "__main__":
    main()


