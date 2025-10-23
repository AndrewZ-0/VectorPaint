from VectorPaintController import VectorPaintController
from VectorPaintModel import VectorPaintModel
from VectorPaintView import VectorPaintView


model = VectorPaintModel()
controller = VectorPaintController(model)
view = VectorPaintView(controller, model)
view.mainloop()
