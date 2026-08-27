import time
import subprocess
import platform
import re
import json
from datetime import datetime


class NetworkMonitor:
    def __init__(self, targets, interval=5):
        self.targets = targets        # لیست IPهای مورد پایش
        self.interval = interval      # فاصله زمانی بین هر پایش (ثانیه)
        self.history = {target: [] for target in targets}

    def ping_target(self, target):
        """اجرای دستور Ping و استخراج Latency و status"""
        param = "-n" if platform.system().lower() == "windows" else "-c"
        command = ["ping", param, "1", target]

        try:
            output = subprocess.check_output(
                command, stderr=subprocess.STDOUT, universal_newlines=True)

            # استخراج Latency از خروجی متنی با Regex
            time_match = re.search(r"time[=<](\d+ms|\d+\.\d+ms)", output)
            latency = time_match.group(1) if time_match else "N/A"

            return {"status": "UP", "latency": latency}
        except (subprocess.CalledProcessError, Exception):
            return {"status": "DOWN", "latency": "N/A"}

    def send_alert(self, target, status):
        """ارسال هشدار در صورت قطعی دستگاه"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        alert_msg = f"[ALERT] {timestamp} - Host {target} is {status}!"
        print(f"\033[91m{alert_msg}\033[0m")  # چاپ متن به رنگ قرمز

    def run_check(self):
        """یک دور پایش تمام اهداف و ثبت وضعیت"""
        print(
            f"\n--- Running Health Check ({datetime.now().strftime('%H:%M:%S')}) ---")

        for target in self.targets:
            res = self.ping_target(target)

            # ذخیره در تاریخچه
            record = {
                "timestamp": datetime.now().isoformat(),
                "status": res["status"],
                "latency": res["latency"]
            }
            self.history[target].append(record)

            if res["status"] == "UP":
                print(f"[+] {target} | Status: UP | Latency: {res['latency']}")
            else:
                self.send_alert(target, res["status"])

    def export_metrics(self, filename="monitor_metrics.json"):
        """ذخیره متریک‌های پایش در فایل JSON"""
        with open(filename, "w") as f:
            json.dump(self.history, f, indent=4)
        print(f"\n[+] Metrics saved to {filename}")


if __name__ == "__main__":
    # لیست IPهای نمونه برای تست (DNS گوگل و یک IP نامعتبر برای تست هشدار)
    nodes_to_monitor = ["8.8.8.8", "1.1.1.1", "192.0.2.1"]

    monitor = NetworkMonitor(targets=nodes_to_monitor, interval=3)

    # اجرا برای ۳ دور تست پایش
    for _ in range(3):
        monitor.run_check()
        time.sleep(monitor.interval)

    monitor.export_metrics()
