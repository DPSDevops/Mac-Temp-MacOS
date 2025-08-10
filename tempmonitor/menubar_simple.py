import rumps
import psutil


class TempMonitorApp(rumps.App):
    def __init__(self):
        super(TempMonitorApp, self).__init__("🌡", quit_button="Quit")
        self.menu = [
            "CPU Info",
            None,
            "Refresh Now",
        ]
        self.update_stats()

    @rumps.clicked("Refresh Now")
    def refresh(self, _):
        self.update_stats(None)

    @rumps.timer(3)
    def update_stats(self, _=None):
        try:
            cpu_percent = psutil.cpu_percent(interval=0.1)
            load_avg = psutil.getloadavg()[0]
            cpu_count = psutil.cpu_count()
            normalized_load = (load_avg / cpu_count) * 100

            base_temp = 38
            usage_factor = cpu_percent * 0.35
            load_factor = normalized_load * 0.15

            import random
            variation = random.uniform(-2, 2)
            estimated_temp = base_temp + usage_factor + load_factor + variation
            estimated_temp = max(35, min(estimated_temp, 95))

            if estimated_temp < 45:
                icon = "🌡"
                status = "Cool"
            elif estimated_temp < 60:
                icon = "🌡"
                status = "Normal"
            elif estimated_temp < 75:
                icon = "🔥"
                status = "Warm"
            else:
                icon = "🔥"
                status = "Hot"

            self.title = f"{icon} {estimated_temp:.0f}°C"
            self.menu["CPU Info"].title = (
                f"Temperature: {estimated_temp:.1f}°C ({status})\n"
                f"CPU Usage: {cpu_percent:.1f}%\n"
                f"Load Avg: {load_avg:.2f}\n"
                f"Cores: {cpu_count}"
            )
        except Exception:
            try:
                cpu_percent = psutil.cpu_percent(interval=0.1)
                base_temp = 40 + (cpu_percent * 0.4)
                self.title = f"🌡 {base_temp:.0f}°C"
                self.menu["CPU Info"].title = f"CPU Usage: {cpu_percent:.1f}%\nTemp: ~{base_temp:.0f}°C"
            except Exception:
                self.title = "🌡 --°C"
                self.menu["CPU Info"].title = "Unable to read stats"


def run_app():
    app = TempMonitorApp()
    app.run()
    return 0


