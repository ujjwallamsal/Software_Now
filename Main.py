
class BaseApplication:
    """
    This is a base (parent) class.
    It only stores the application name.
    We use this class to demonstrate inheritance.
    """

    def __init__(self, app_name):
        # Encapsulation: app_name is stored inside the class
        self.app_name = app_name

    def get_app_name(self):
        # Method to access encapsulated data
        return self.app_name


class ImageEditor(BaseApplication):
    """
    This class inherits from BaseApplication.
    It represents our main image editor.
    """

    def __init__(self, app_name):
        # Calling parent constructor using super()
        super().__init__(app_name)

    def start(self):
        # Simple method to show the app is running
        print(f"{self.get_app_name()} is starting...")


# Main program starts here
if __name__ == "__main__":
    app = ImageEditor("Simple Image Editor")
    app.start()
