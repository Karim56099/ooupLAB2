#include <iostream>
#include <vector>

// OOP rjesenje koje postuje OCP (Open-Closed Principle):
// - Klasa Shape je OTVORENA za prosirenje (mozemo dodavati nove oblike nasljedivanjem)
// - Klasa Shape je ZATVORENA za modifikaciju (ne moramo dirati postojeci kod)
// Dodavanje novog oblika = samo nova klasa koja nasljeduje Shape. Nista drugo ne diramo.

struct Point{ int x; int y; };

class Shape{
public:
  virtual void draw() = 0;
  virtual void move(int dx, int dy) = 0;
  virtual ~Shape(){}
};

class Circle : public Shape{
  double radius_;
  Point center_;
public:
  void draw() override {
    std::cerr << "in drawCircle\n";
  }
  void move(int dx, int dy) override {
    center_.x += dx;
    center_.y += dy;
    std::cerr << "moveCircle to (" << center_.x << ", " << center_.y << ")\n";
  }
};

class Square : public Shape{
  double side_;
  Point center_;
public:
  void draw() override {
    std::cerr << "in drawSquare\n";
  }
  void move(int dx, int dy) override {
    center_.x += dx;
    center_.y += dy;
    std::cerr << "moveSquare to (" << center_.x << ", " << center_.y << ")\n";
  }
};

// Dodavanje Rhomb-a je trivijalno - samo nova klasa, nista drugo ne diramo!
class Rhomb : public Shape{
  double side_;
  double angle_;
  Point center_;
public:
  void draw() override {
    std::cerr << "in drawRhomb\n";
  }
  void move(int dx, int dy) override {
    center_.x += dx;
    center_.y += dy;
    std::cerr << "moveRhomb to (" << center_.x << ", " << center_.y << ")\n";
  }
};

// Ove funkcije rade s BILO KOJIM oblikom - ne moramo ih nikad mijenjati!
void drawShapes(std::vector<Shape*>& shapes){
  for (Shape* s : shapes){
    s->draw();
  }
}

void moveShapes(std::vector<Shape*>& shapes, int dx, int dy){
  for (Shape* s : shapes){
    s->move(dx, dy);
  }
}

int main(){
  std::vector<Shape*> shapes;
  shapes.push_back(new Circle);
  shapes.push_back(new Square);
  shapes.push_back(new Square);
  shapes.push_back(new Circle);
  shapes.push_back(new Rhomb);

  drawShapes(shapes);
  std::cerr << "\n";
  moveShapes(shapes, 3, 5);

  for (Shape* s : shapes) delete s;
  return 0;
}
