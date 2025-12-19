from pynput import keyboard


class KeyboardController:
    def __init__(self, ptz_client, cfg):
        self.ptz = ptz_client
        self.cfg = cfg
        self.listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release,
        )

    def start(self):
        self.listener.start()
        self.listener.join()

    def on_press(self, key):
        try:
            if key == keyboard.Key.up:
                self.ptz.tilt(self.cfg.tilt_speed)
            elif key == keyboard.Key.down:
                self.ptz.tilt(-self.cfg.tilt_speed)
            elif key == keyboard.Key.left:
                self.ptz.pan(-self.cfg.pan_speed)
            elif key == keyboard.Key.right:
                self.ptz.pan(self.cfg.pan_speed)
            elif key.char == "+":
                self.ptz.zoom(self.cfg.zoom_speed)
            elif key.char == "-":
                self.ptz.zoom(-self.cfg.zoom_speed)
        except AttributeError:
            pass

    def on_release(self, key):
        if key in (
            keyboard.Key.up,
            keyboard.Key.down,
            keyboard.Key.left,
            keyboard.Key.right,
        ):
            self.ptz.stop_pan_tilt()


