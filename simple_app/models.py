class Todo:
    def __init__(self, title):
        self.id = id(self)
        self.title = title
        self.completed = False

    def __repr__(self):
        return f"Todo(id={self.id}, title='{self.title}', completed={self.completed})"
