from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

Window.clearcolor = (0.12, 0.12, 0.18, 1)

class TimerApp(App):
    def build(self):
        self.total_secs = 0
        self.running = False
        self.event = None

        layout = BoxLayout(orientation="vertical", padding=30, spacing=20)

        self.title_label = Label(
            text="Welcome to the hour", font_size="24sp", bold=True
        )
        layout.add_widget(self.title_label)

        self.entry = TextInput(
            hint_text="Enter minutes (e.g. 5)",
            multiline=False,
            input_filter="int",
            font_size="22sp",
            halign="center",
            size_hint=(1, 0.25),
        )
        layout.add_widget(self.entry)

        self.start_btn = Button(
            text="Start Timer",
            font_size="20sp",
            bold=True,
            background_color=(0.54, 0.71, 0.98, 1),
            size_hint=(1, 0.25),
        )
        self.start_btn.bind(on_press=self.start_timer)
        layout.add_widget(self.start_btn)

        self.time_label = Label(
            text="00 : 00",
            font_size="48sp",
            bold=True,
            color=(0.98, 0.89, 0.69, 1),
        )
        layout.add_widget(self.time_label)

        self.status_label = Label(text="Ready", font_size="16sp")
        layout.add_widget(self.status_label)

        return layout

    def start_timer(self, instance):
        if not self.running and self.entry.text != "":
            mins = int(self.entry.text)
            if mins > 0:
                self.total_secs = mins * 60
                self.running = True
                self.status_label.text = "Counting down..."
                self.event = Clock.schedule_interval(self.update_timer, 1)

    def update_timer(self, dt):
        if self.total_secs > 0:
            mins = self.total_secs // 60
            secs = self.total_secs % 60
            self.time_label.text = f"{mins:02d} : {secs:02d}"
            self.total_secs -= 1
        else:
            self.time_label.text = "00 : 00"
            self.status_label.text = "The time you set has ended."
            self.running = False
            return False

if __name__ == "__main__":
    TimerApp().run()
