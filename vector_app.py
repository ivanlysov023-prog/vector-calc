import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import math

class VectorCalculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=10, spacing=10, **kwargs)
        
        self.add_widget(Label(text="Вектор 1 (x, y):", size_hint_y=None, height=30))
        self.v1_input = TextInput(text="3, 4", multiline=False, size_hint_y=None, height=40)
        self.add_widget(self.v1_input)
        
        self.add_widget(Label(text="Вектор 2 (x, y):", size_hint_y=None, height=30))
        self.v2_input = TextInput(text="1, 2", multiline=False, size_hint_y=None, height=40)
        self.add_widget(self.v2_input)
        
        btn = Button(text="Вычислить", size_hint_y=None, height=50)
        btn.bind(on_press=self.calculate)
        self.add_widget(btn)
        
        self.result_label = Label(text="Результат здесь", size_hint_y=None, height=100)
        self.add_widget(self.result_label)

    def calculate(self, instance):
        try:
            v1 = [float(x) for x in self.v1_input.text.split(',')]
            v2 = [float(x) for x in self.v2_input.text.split(',')]
            
            add = [v1[0]+v2[0], v1[1]+v2[1]]
            dot = v1[0]*v2[0] + v1[1]*v2[1]
            length = math.sqrt(v1[0]**2 + v1[1]**2)
            
            result = f"Сумма: {add}\nСкаляр: {dot}\nДлина v1: {length:.2f}"
            self.result_label.text = result
        except Exception as e:
            self.result_label.text = f"Ошибка: {e}"

class VectorApp(App):
    def build(self):
        return VectorCalculator()

if __name__ == '__main__':
    VectorApp().run()
