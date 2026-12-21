import math


class Circle:

  def __init__(self, radius):
    self.radius = radius

  def getArea(self):
    return math.pi * self.radius * self.radius

  def getCircumference(self):
    return 2 * math.pi * self.radius


def showradius():
  c = Circle(5)
  print("Area =", c.getArea())
  print("Circumference =", c.getCircumference())


showradius()