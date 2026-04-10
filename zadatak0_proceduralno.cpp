#include <iostream>
#include <assert.h>
#include <stdlib.h>

struct Point{ int x; int y; };
struct Shape{ enum EType {circle, square}; EType type_; };
struct Circle{ Shape::EType type_; double radius_; Point center_; };
struct Square{ Shape::EType type_; double side_; Point center_; };

void drawSquare(struct Square*){ std::cerr <<"in drawSquare\n"; }
void drawCircle(struct Circle*){ std::cerr <<"in drawCircle\n"; }

void moveSquare(struct Square* s, int dx, int dy){
  s->center_.x += dx;
  s->center_.y += dy;
  std::cerr << "moveSquare to (" << s->center_.x << ", " << s->center_.y << ")\n";
}

void moveCircle(struct Circle* c, int dx, int dy){
  c->center_.x += dx;
  c->center_.y += dy;
  std::cerr << "moveCircle to (" << c->center_.x << ", " << c->center_.y << ")\n";
}

void drawShapes(Shape** shapes, int n){
  for (int i=0; i<n; ++i){
    struct Shape* s = shapes[i];
    switch (s->type_){
    case Shape::square: drawSquare((struct Square*)s); break;
    case Shape::circle: drawCircle((struct Circle*)s); break;
    default: assert(0); exit(0);
    }
  }
}

void moveShapes(Shape** shapes, int n, int dx, int dy){
  for (int i=0; i<n; ++i){
    struct Shape* s = shapes[i];
    switch (s->type_){
    case Shape::square: moveSquare((struct Square*)s, dx, dy); break;
    case Shape::circle: moveCircle((struct Circle*)s, dx, dy); break;
    default: assert(0); exit(0);
    }
  }
}

int main(){
  Shape* shapes[4];
  shapes[0]=(Shape*)new Circle; shapes[0]->type_=Shape::circle;
  shapes[1]=(Shape*)new Square; shapes[1]->type_=Shape::square;
  shapes[2]=(Shape*)new Square; shapes[2]->type_=Shape::square;
  shapes[3]=(Shape*)new Circle; shapes[3]->type_=Shape::circle;

  drawShapes(shapes, 4);
  std::cerr << "\n";
  moveShapes(shapes, 4, 3, 5);

  for(int i=0; i<4; ++i) delete shapes[i];
  return 0;
}
