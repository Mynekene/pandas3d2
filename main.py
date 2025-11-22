from direct.showbase.ShowBase import ShowBase

class MyApp(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.model = loader.loadModel("Sailboat.egg")
        self.model.setColor(0, 1, 0, 0.5)
        self.model.reparentTo(render)
        self.model.setScale(100)
        self.model.setPos(0, 100, -10)

game = MyApp()
game.run()