from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox
from kivy.core.window import Window
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle

Window.clearcolor = (0.95, 0.95, 0.95, 1)

class ToDoApp(App):
    def build(self):
        self.tasks = []
        self.row_count = 0
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        # input box
        self.input = TextInput(hint_text='Enter stuff here',
                               size_hint_y=None,
                               height=40,
                               multiline=False,
                               padding=[10, 10])
        self.layout.add_widget(self.input)

        # button
        add_btn = Button(text='Add task',
                         size_hint_y=None,
                         height=40,
                         background_color=(0.3, 0.6, 0.9, 1),
                         color=(1, 1, 1, 1))
        add_btn.bind(on_press=self.add_task)
        self.layout.add_widget(add_btn)

        scroll = ScrollView()
        self.task_list = BoxLayout(orientation='vertical',
                                   spacing=5,
                                   size_hint_y=None)
        self.task_list.bind(minimum_height=self.task_list.setter('height'))

        scroll.add_widget(self.task_list)
        self.layout.add_widget(scroll)

        # task list container
        # self.task_list = BoxLayout(orientation='vertical', spacing=5)
        # self.layout.add_widget(self.task_list)

        # delete
        delete_btn = Button(text='Delete Selected',
                            size_hint_y=None,
                            height=40,
                            background_color=(0.8, 0.3, 0.3, 1),
                            color=(1, 1, 1, 1))
        delete_btn.bind(on_press=self.delete_selected)
        self.layout.add_widget(delete_btn)

        return self.layout
    
    def add_task(self, instance):
        task = self.input.text.strip()

        if task:
            self.row_count += 1

            task_row = BoxLayout(orientation='horizontal', size_hint_y=None, height=30, spacing=10)

            # alternating background color
            with task_row.canvas.before:
                if self.row_count % 2 == 0:
                    Color(0.9, 0.9, 0.9, 1)
                else:
                    Color(0.95, 0.95, 0.95, 1)
                task_row.bg = Rectangle(pos=task_row.pos, size=task_row.size)
            
            task_row.bind(
                pos=lambda instance, value: setattr(task_row.bg, 'pos', value),
                size=lambda instance, value: setattr(task_row.bg, 'size', value)
            )

            # task_row.padding = [5, 2]

            checkbox = CheckBox(size_hint_x=None, width=40)
            checkbox.color = (0, 0, 0, 1)

            self.tasks.append(task)
            task_label = Label(text=task,
                           color=(0.2, 0.2, 0.2, 1),
                           halign='left',
                           valign='middle')
            task_label.bind(size=task_label.setter('text_size'))
            
            task_row.add_widget(task_label)
            task_row.add_widget(checkbox)
            self.task_list.add_widget(task_row)
            self.input.text = ''
    
    def delete_selected(self, instance):
        rows_to_remove = []
        for row in self.task_list.children:
            checkbox = row.children[0]
            if checkbox.active:
                rows_to_remove.append(row)
        
        for row in rows_to_remove:
            self.task_list.remove_widget(row)

ToDoApp().run()
