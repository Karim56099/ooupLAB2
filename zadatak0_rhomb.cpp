#include <iostream>
#include <assert.h>
#include <stdlib.h>

// NAPOMENA: Ovaj kod demonstrira problem krhkosti (fragilnosti) proceduralnog pristupa.
// Dodavanjem novog oblika Rhomb moramo:
//   1) Dodati novu vrijednost u enum EType
//   2) Napisati novu strukturu Rhomb
//   3) Napisati novu funkciju drawRhomb
//   4) Napisati novu funkciju moveRhomb
//   5) Dodati novi case u switch unutar drawShapes
//   6) Dodati novi case u switch unutar moveShapes
//   7) ...i svaku buducu funkciju koja radi sa Shape-ovima
//
// To je tzv. DOMINO-EFEKT: jedna promjena (dodavanje novog oblika) zahtijeva
// promjene na mnogo mjesta u kodu. Sto vise funkcija imamo (draw, move, scale,
// rotate...), to je vise mjesta koja moramo azurirati.
// Ovo direktno krsi OCP (Open-Closed Principle) - kod nije zatvoren za modifikaciju.

struct Point{ int x; int y; };
struct Shape{ enum EType {circle, square, rhomb}; EType type_; };  // <-- moramo dodati rhomb u enum
struct Circle{ Shape::EType type_; double radius_; Point center_; };
struct Square{ Shape::EType type_; double side_; Point center_; };
struct Rhomb{ Shape::EType type_; double side_; double angle_; Point center_; };  // <-- nova struktura

void drawSquare(struct Square*){ std::cerr <<"in drawSquare\n"; }
void drawCircle(struct Circle*){ std::cerr <<"in drawCircle\n"; }
void drawRhomb(struct Rhomb*){ std::cerr <<"in drawRhomb\n"; }  // <-- nova funkcija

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

void moveRhomb(struct Rhomb* r, int dx, int dy){  // <-- nova funkcija
  r->center_.x += dx;
  r->center_.y += dy;
  std::cerr << "moveRhomb to (" << r->center_.x << ", " << r->center_.y << ")\n";
}

// Moramo dodati novi case u SVAKI switch - domino-efekt!
void drawShapes(Shape** shapes, int n){
  for (int i=0; i<n; ++i){
    struct Shape* s = shapes[i];
    switch (s->type_){
    case Shape::square: drawSquare((struct Square*)s); break;
    case Shape::circle: drawCircle((struct Circle*)s); break;
    case Shape::rhomb:  drawRhomb((struct Rhomb*)s); break;  // <-- novi case
    default: assert(0); exit(0);
    }
  }
}

// I ovdje moramo dodati novi case!
void moveShapes(Shape** shapes, int n, int dx, int dy){
  for (int i=0; i<n; ++i){
    struct Shape* s = shapes[i];
    switch (s->type_){
    case Shape::square: moveSquare((struct Square*)s, dx, dy); break;
    case Shape::circle: moveCircle((struct Circle*)s, dx, dy); break;
    case Shape::rhomb:  moveRhomb((struct Rhomb*)s, dx, dy); break;  // <-- novi case
    default: assert(0); exit(0);
    }
  }
}

// Zamislite da imamo jos rotate, scale, serialize... svaka od tih funkcija
// bi trebala svoj switch s novim case-om za Rhomb. To je neodrzivo!

int main(){
  Shape* shapes[5];
  shapes[0]=(Shape*)new Circle; shapes[0]->type_=Shape::circle;
  shapes[1]=(Shape*)new Square; shapes[1]->type_=Shape::square;
  shapes[2]=(Shape*)new Square; shapes[2]->type_=Shape::square;
  shapes[3]=(Shape*)new Circle; shapes[3]->type_=Shape::circle;
  shapes[4]=(Shape*)new Rhomb;  shapes[4]->type_=Shape::rhomb;  // <-- novi objekt

  drawShapes(shapes, 5);
  std::cerr << "\n";
  moveShapes(shapes, 5, 3, 5);

  for(int i=0; i<5; ++i) delete shapes[i];
  return 0;
}
