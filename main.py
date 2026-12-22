import datetime
import html
import os
import re
import socket
import threading
import time
import urllib.error
import urllib.request

from kivy.app import App
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.utils import platform


class TelnetClient:
    def __init__(self, host: str, port: int = 23, timeout: float = 4.0) -> None:
        self.host = host
        self.port = port
        self.timeout = timeout
        self.sock: socket.socket | None = None

    def connect(self) -> str:
        self.sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
        self.sock.settimeout(1.5)
        time.sleep(0.3)
        return self._read_available()

    def _read_available(self) -> str:
        if not self.sock:
            return ""
        chunks: list[bytes] = []
        while True:
            try:
                data = self.sock.recv(4096)
                if not data:
                    break
                cleaned = self._strip_iac(data)
                if cleaned:
                    chunks.append(cleaned)
                if len(data) < 4096:
                    break
            except (socket.timeout, OSError):
                break
        return b"".join(chunks).decode("utf-8", errors="ignore")

    @staticmethod
    def _strip_iac(data: bytes) -> bytes:
        out = bytearray()
        i = 0
        while i < len(data):
            if data[i] == 255 and i + 2 < len(data):
                i += 3
            else:
                out.append(data[i])
                i += 1
        return bytes(out)

    def send_cmd(self, cmd: str, wait: float = 0.65) -> str:
        if not self.sock:
            raise RuntimeError("Belum terhubung ke Telnet.")
        self.sock.sendall((cmd + "\r\n").encode("utf-8"))
        time.sleep(wait)
        return self._read_available()

    def login(self, username: str, password: str) -> str:
        logs = []
        banner = self.connect()
        if banner:
            logs.append(banner.strip())
        if username:
            r1 = self.send_cmd(username, wait=0.5)
            if r1:
                logs.append(r1.strip())
        if password:
            r2 = self.send_cmd(password, wait=0.75)
            if r2:
                logs.append(r2.strip())
        return "\n".join(logs)

    def close(self) -> None:
        if self.sock:
            try:
                self.sock.close()
            except OSError:
                pass
            self.sock = None


class UnlockFiberhomeRoot(BoxLayout):
    def __init__(self, **kwargs) -> None:
        super().__init__(orientation="vertical", padding=8, spacing=6, **kwargs)
        self.client: TelnetClient | None = None
        self.info_labels: dict[str, Label] = {}
        self.lan_checks: list[CheckBox] = []
        self._build_ui()

    def _build_ui(self) -> None:
        hdr = BoxLayout(orientation="vertical", size_hint_y=None, height=58, padding=6)
        self.title_lbl = Label(
            text="[b]UNLOCK FIBERHOME (shiegiet)[/b]",
            markup=True,
            color=(0.98, 0.80, 0.08, 1),
            font_size="18sp",
            halign="left",
            valign="middle",
        )
        self.title_lbl.bind(size=self.title_lbl.setter("text_size"))
        sub_lbl = Label(
            text="Port Scan + Web Info + Telnet CLI Helper (Tanpa Auto-Crack)",
            color=(0.85, 0.92, 1, 1),
            font_size="11sp",
            halign="left",
            valign="middle",
        )
        sub_lbl.bind(size=sub_lbl.setter("text_size"))
        hdr.add_widget(self.title_lbl)
        hdr.add_widget(sub_lbl)
        self.add_widget(hdr)

        p1 = GridLayout(cols=2, size_hint_y=None, height=110, spacing=4)
        p1.add_widget(Label(text="IP ONT:", size_hint_x=0.35))
        self.ip_in = TextInput(text="192.168.1.1", multiline=False)
        p1.add_widget(self.ip_in)

        p1.add_widget(Label(text="User Web:", size_hint_x=0.35))
        self.user_in = TextInput(text="admin", multiline=False)
        p1.add_widget(self.user_in)

        p1.add_widget(Label(text="Pass Superadmin:", size_hint_x=0.35))
        self.pass_in = TextInput(text="", password=True, multiline=False)
        p1.add_widget(self.pass_in)
        self.add_widget(p1)

        row_btn1 = BoxLayout(size_hint_y=None, height=40, spacing=6)
        self.btn_detect = Button(text="Deteksi ONT Telnet", on_press=lambda _x: self.detect_full())
        btn_probe = Button(text="Cek Port & Web", on_press=lambda _x: self.probe_web_and_ports())
        btn_manual = Button(text="Isi Manual", on_press=lambda _x: self.open_manual_popup())
        row_btn1.add_widget(self.btn_detect)
        row_btn1.add_widget(btn_probe)
        row_btn1.add_widget(btn_manual)
        self.add_widget(row_btn1)

        info_grid = GridLayout(cols=2, size_hint_y=None, height=140, spacing=2)
        defaults = {
            "Model": "-",
            "Firmware": "-",
            "GPON SN": "-",
            "MAC": "-",
            "Operator": "-",
            "Telnet": "CLOSED",
            "PC IP": self._local_ip(),
        }
        for k, v in defaults.items():
            info_grid.add_widget(Label(text=f"{k}:", halign="left", size_hint_x=0.35))
            lbl = Label(text=v, halign="left", color=(0.45, 0.85, 1, 1))
            lbl.bind(size=lbl.setter("text_size"))
            self.info_labels[k] = lbl
            info_grid.add_widget(lbl)
        self.add_widget(info_grid)

        row_btn2 = BoxLayout(size_hint_y=None, height=36, spacing=6)
        row_btn2.add_widget(Button(text="Salin Telnet", on_press=lambda _x: self.copy_telnet_status()))
        row_btn2.add_widget(Button(text="Bersihkan Log", on_press=lambda _x: self.clear_log()))
        row_btn2.add_widget(Button(text="Simpan .txt", on_press=lambda _x: self.export_log()))
        self.add_widget(row_btn2)

        vlan_row = BoxLayout(size_hint_y=None, height=38, spacing=6)
        vlan_row.add_widget(Label(text="VLAN ID:", size_hint_x=0.25))
        self.vlan_in = TextInput(text="100", multiline=False, size_hint_x=0.25)
        vlan_row.add_widget(self.vlan_in)

        for idx in range(1, 5):
            cb = CheckBox(active=(idx == 1), size_hint_x=0.12)
            self.lan_checks.append(cb)
            vlan_row.add_widget(Label(text=f"L{idx}", size_hint_x=0.08))
            vlan_row.add_widget(cb)

        vlan_row.add_widget(
            Button(text="Draft WAN", size_hint_x=0.3, on_press=lambda _x: self.preview_vlan())
        )
        self.add_widget(vlan_row)

        cmd_row = BoxLayout(size_hint_y=None, height=38, spacing=6)
        self.cmd_in = TextInput(text="show version", multiline=False)
        cmd_row.add_widget(self.cmd_in)
        cmd_row.add_widget(
            Button(text="Kirim", size_hint_x=0.28, on_press=lambda _x: self.send_command())
        )
        self.add_widget(cmd_row)

        self.status_lbl = Label(text="Status: Disconnected", size_hint_y=None, height=24, halign="left")
        self.status_lbl.bind(size=self.status_lbl.setter("text_size"))
        self.add_widget(self.status_lbl)

        self.log_view = TextInput(
            text="",
            readonly=True,
            background_color=(0.04, 0.06, 0.12, 1),
            foreground_color=(0.89, 0.91, 0.94, 1),
            font_size="12sp",
        )
        self.add_widget(self.log_view)

    @staticmethod
    def _local_ip() -> str:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect(("8.8.8.8", 80))
                return s.getsockname()[0]
        except OSError:
            return "127.0.0.1"

    def append_log(self, msg: str) -> None:
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        Clock.schedule_once(lambda _dt: self._write_log(f"[{ts}] {msg}"))

    def _write_log(self, line: str) -> None:
        self.log_view.text = (self.log_view.text + "\n" + line).strip()

    def clear_log(self) -> None:
        self.log_view.text = ""

    def copy_telnet_status(self) -> None:
        val = self.info_labels["Telnet"].text
        Clipboard.copy(val)
        self.append_log(f"Status Telnet disalin: {val}")

    def open_manual_popup(self) -> None:
        box = BoxLayout(orientation="vertical", padding=8, spacing=6)
        inputs: dict[str, TextInput] = {}
        defaults = {
            "Model": "HG6145D2",
            "Firmware": "RP4742",
            "GPON SN": "FHTTC2F0577B",
            "MAC": "0C:74:74:47:A4:90",
            "Operator": "HSGQ-OLT",
        }
        for k, d in defaults.items():
            row = BoxLayout(size_hint_y=None, height=36)
            row.add_widget(Label(text=f"{k}:", size_hint_x=0.35))
            cur = self.info_labels[k].text
            ti = TextInput(text=d if cur == "-" else cur, multiline=False)
            inputs[k] = ti
            row.add_widget(ti)
            box.add_widget(row)

        popup = Popup(title="Isi Info ONT Manual", content=box, size_hint=(0.92, 0.72))

        def save_and_close(_btn) -> None:
            for k, ti in inputs.items():
                self.info_labels[k].text = ti.text.strip() or "-"
            self.append_log("Info ONT diperbarui secara manual.")
            popup.dismiss()

        box.add_widget(Button(text="Simpan", size_hint_y=None, height=40, on_press=save_and_close))
        popup.open()

    def probe_web_and_ports(self) -> None:
        ip = self.ip_in.text.strip() or "192.168.1.1"
        threading.Thread(target=self._probe_worker, args=(ip,), daemon=True).start()

    def _probe_worker(self, ip: str) -> None:
        self.append_log(f"Cek port ONT {ip}...")
        open_ports = []
        for port, label in [(80, "HTTP"), (443, "HTTPS"), (23, "Telnet")]:
            try:
                with socket.create_connection((ip, port), timeout=1.8):
                    open_ports.append(port)
                    self.append_log(f"[OK] {label} port {port} terbuka")
            except OSError:
                self.append_log(f"[--] {label} port {port} tertutup/timeout")

        if 23 not in open_ports:
            Clock.schedule_once(lambda _dt: setattr(self.info_labels["Telnet"], "text", "CLOSED"))

        if 80 in open_ports:
            self._fetch_web_status(ip)

    def _fetch_web_status(self, ip: str) -> None:
        url = f"http://{ip}/html/main_inter.html"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=3.0) as resp:
                raw = resp.read().decode("utf-8", errors="ignore")
            text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
            self._parse_info(text)
            self.append_log("Respons Web UI terbaca.")
        except urllib.error.HTTPError as exc:
            self.append_log(f"Web UI butuh login (HTTP {exc.code}).")
        except Exception as exc:
            self.append_log(f"Gagal baca Web UI: {exc}")

    def detect_full(self) -> None:
        if self.client:
            self.client.close()
            self.client = None
            self.btn_detect.text = "Deteksi ONT Telnet"
            self.status_lbl.text = "Status: Disconnected"
            self.append_log("Sesi Telnet ditutup.")
            return

        ip = self.ip_in.text.strip() or "192.168.1.1"
        user = self.user_in.text.strip()
        pwd = self.pass_in.text
        threading.Thread(target=self._connect_worker, args=(ip, user, pwd), daemon=True).start()

    def _connect_worker(self, ip: str, user: str, pwd: str) -> None:
        self._probe_worker(ip)
        try:
            cli = TelnetClient(ip, 23)
            out = cli.login(user, pwd)
            self.client = cli
            Clock.schedule_once(lambda _dt: self._set_connected(ip))
            self.append_log("Telnet terhubung.")
            if out:
                self.append_log(out)
                self._parse_info(out)
        except Exception as exc:
            Clock.schedule_once(lambda _dt: setattr(self.info_labels["Telnet"], "text", "CLOSED"))
            self.append_log(f"[ERR] Telnet gagal: {exc}")

    def _set_connected(self, ip: str) -> None:
        self.btn_detect.text = "Putus Telnet"
        self.status_lbl.text = f"Status: Connected ({ip}:23)"
        self.info_labels["Telnet"].text = "OPEN/ACTIVE"

    def _parse_info(self, text: str) -> None:
        patterns = {
            "Model": r"(?:Device Model|Model|ONT Type)\s*[:=]\s*([^\r\n]+)",
            "Firmware": r"(?:Software Version|Firmware|Version)\s*[:=]\s*([^\r\n]+)",
            "GPON SN": r"(?:Serial Number|GPON SN|SN)\s*[:=]\s*([^\r\n]+)",
            "MAC": r"([0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5})",
        }
        for key, pat in patterns.items():
            m = re.search(pat, text)
            if m:
                val = m.group(1).strip().split()[0] if key == "Model" else m.group(1).strip()
                Clock.schedule_once(lambda _dt, k=key, v=val: setattr(self.info_labels[k], "text", v))

    def send_command(self) -> None:
        cmd = self.cmd_in.text.strip()
        if not cmd:
            return
        if not self.client:
            self.append_log("[WARN] Belum terhubung ke Telnet.")
            return
        threading.Thread(target=self._cmd_worker, args=(cmd,), daemon=True).start()

    def _cmd_worker(self, cmd: str) -> None:
        self.append_log(f">> {cmd}")
        try:
            assert self.client is not None
            out = self.client.send_cmd(cmd)
            self.append_log(out.strip() or "(tidak ada respons)")
        except Exception as exc:
            self.append_log(f"[ERR] {exc}")

    def preview_vlan(self) -> None:
        vlan = self.vlan_in.text.strip() or "100"
        ports = [f"LAN{i}" for i, cb in enumerate(self.lan_checks, start=1) if cb.active]
        bind = ", ".join(ports) if ports else "NONE"
        self.append_log(f"[WAN BRIDGE DRAFT] VLAN={vlan} | Binding={bind}")

    def _log_dir(self) -> str:
        if platform == "android":
            try:
                from android.storage import primary_external_storage_path

                base = os.path.join(primary_external_storage_path(), "Download", "shiegiet_fh")
                os.makedirs(base, exist_ok=True)
                return base
            except Exception:
                pass
        return os.getcwd()

    def export_log(self) -> None:
        fname = f"unlock_fh_log_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        path = os.path.join(self._log_dir(), fname)
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.log_view.text.strip())
            self.append_log(f"Log disimpan ke {path}")
        except Exception as exc:
            self.append_log(f"[ERR] Gagal simpan log: {exc}")


class UnlockFiberhomeApk(App):
    def build(self):
        self.title = "shiegiet unlock fiberhome"
        return UnlockFiberhomeRoot()


if __name__ == "__main__":
    UnlockFiberhomeApk().run()