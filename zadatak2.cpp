#include <iostream>
#include <vector>
#include <string>
#include <set>


template <typename Iterator, typename Predicate>
Iterator mymax(Iterator first, Iterator last, Predicate pred){
  Iterator max_it = first;
  for (Iterator it = first; it != last; ++it){
    if (pred(*it, *max_it)){
      max_it = it;
    }
  }
  return max_it;
}

// Kriterijske funkcije - primaju reference na podatke
bool gt_int(const int& a, const int& b){ return a > b; }
bool gt_char(const char& a, const char& b){ return a > b; }
bool gt_str(const std::string& a, const std::string& b){ return a > b; }

int main(){
  // Test s poljem int-ova - dedukcija tipova, raw pointer stil kao u uputama
  int arr_int[] = { 1, 3, 5, 7, 4, 6, 9, 2, 0 };
  const int* maxint = mymax(&arr_int[0],
    &arr_int[sizeof(arr_int)/sizeof(*arr_int)], gt_int);
  std::cout << "Max int: " << *maxint << std::endl;

  // Test sa std::string
  std::string arr_str[] = {"Gle", "malu", "vocku", "poslije", "kise"};
  auto max_str = mymax(std::begin(arr_str), std::end(arr_str), gt_str);
  std::cout << "Max string: " << *max_str << std::endl;

  // Test sa std::vector
  std::vector<int> vec = {10, 20, 5, 30, 15};
  auto max_vec = mymax(vec.begin(), vec.end(), gt_int);
  std::cout << "Max vector element: " << *max_vec << std::endl;

  // Test sa std::set 
  std::set<int> s = {42, 17, 99, 3, 55};
  auto max_set = mymax(s.begin(), s.end(),
    [](const int& a, const int& b){ return a > b; });
  std::cout << "Max set element: " << *max_set << std::endl;

  // Prednost ovog pristupa u odnosu na C:
  // - Tipska sigurnost u vrijeme kompajliranja (nema void* castova)
  // - Dedukcija tipova - ne moramo eksplicitno navoditi tipove
  // - Radi s bilo kojim spremnikom koji ima iteratore (vector, set, list...)
  // - Kriterijska funkcija moze biti lambda, funkcija, funktor
  // - Nema racunanja velicine elemenata (size_t size) - kompajler to zna

  return 0;
}
