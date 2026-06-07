from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.core.window import Window

#розмір екрану для пк
Window.size = (450, 700)
Window.clearcolor = (1,1,1,1)

class Menu(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical',
                           padding="20dp",
                           spacing="20dp")
        img_title = Image(source='icons8-home-150.png',
                          size_hint=(1, .5))
        layout.add_widget(img_title)

        lbl_text = Label(text='Main Menu',
                         font_size="32sp",
                         size_hint=(1, .2))
        layout.add_widget(lbl_text)

        btn_play = Button(text="Play",
                          font_size="20sp",
                          size_hint=(1, .15))
        btn_play.bind(on_press=self.go_game)
        layout.add_widget(btn_play)

        btn_settings = Button(text="Settings",
                          font_size="20sp",
                          size_hint=(1, .15))
        btn_settings.bind(on_press=self.go_settings)
        layout.add_widget(btn_settings)

        btn_exit = Button(text="Exit",
                          font_size="20sp",
                          size_hint=(1, .15))
        btn_exit.bind(on_press=self.exit_app)
        layout.add_widget(btn_exit)

        #
        self.add_widget(layout)

    def go_game(self, *args):
        self.manager.current = 'game'
    def go_settings(self, *args):
        self.manager.current = 'settings'
    def exit_app(self,  *args):
        app.stop()
    
class Game(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical",
                           padding="20dp",
                           spacing="20dp")
        lb_game = Label(text='Game screen',
                         font_size="32sp",
                         color=(0,0,0,1))
        layout.add_widget(lb_game)

        btn_click = Button(text='CLICK',
                           font_size = '18sp',
                           size_hint=(1, .2),
                          background_color=(0,1,0,1))
        btn_click.bind(on_press=self.print_click)
        layout.add_widget(btn_click)

        btn_back = Button(text='Back to menu',
                          font_size="18sp",
                          size_hint=(1,.2)
                          )
        btn_back.bind(on_press=self.go_menu)
        layout.add_widget(btn_back)
        
        self.add_widget(layout)
    def print_click(self, *args):
        print('Click')
    def go_menu(self, *args):
        self.manager.current = "menu"

class MediumApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Menu(name='menu'))
        sm.add_widget(Game(name='game'))
        return sm

app = MediumApp()
app.run()