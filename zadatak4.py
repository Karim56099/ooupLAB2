import math
import random
from abc import ABC, abstractmethod


# --- Strategije za generiranje niza ---

class GeneratorStrategy(ABC):
    @abstractmethod
    def generate(self, n):
        pass


class SequentialGenerator(GeneratorStrategy):
    def __init__(self, start=0, step=1):
        self.start = start
        self.step = step

    def generate(self, n):
        return [self.start + i * self.step for i in range(n)]


class NormalDistributionGenerator(GeneratorStrategy):
    def __init__(self, mean=0, std=1):
        self.mean = mean
        self.std = std

    def generate(self, n):
        return [random.gauss(self.mean, self.std) for _ in range(n)]


class FibonacciGenerator(GeneratorStrategy):
    def generate(self, n):
        seq = []
        a, b = 0, 1
        for _ in range(n):
            seq.append(a)
            a, b = b, a + b
        return seq


# --- Strategije za racunanje percentila ---

class PercentileStrategy(ABC):
    @abstractmethod
    def compute(self, sorted_data, p):
        pass


class NearestRankPercentile(PercentileStrategy):
    """Percentil kao element na najblizem polozaju.
    n_p = p*N/100 + 0.5, vraca element na najblizem polozaju.
    Npr. 80. percentil niza (1,10,50): n_p = 80*3/100 + 0.5 = 2.9 -> 3 -> v[3]=50
    """
    def compute(self, sorted_data, p):
        n = len(sorted_data)
        n_p = p * n / 100.0 + 0.5
        idx = int(round(n_p))
        if idx < 1:
            idx = 1
        if idx > n:
            idx = n
        return sorted_data[idx - 1]


class InterpolatedPercentile(PercentileStrategy):
    """Percentil kao interpolirana vrijednost.
    p(v[i]) = 100*(i-0.5)/N, gdje i pocinje od 1.
    v(p) = v[i] + N*(p - p(v[i]))*(v[i+1] - v[i]) / 100
    Za p < p(v[1]) vraca v[1], za p > p(v[N]) vraca v[N].
    Npr. 80. percentil niza (1,10,50): 
      p(v2)=50, p(v3)=83.33, v(80) = 10 + 3*(80-50)*(50-10)/100 = 46
    """
    def compute(self, sorted_data, p):
        n = len(sorted_data)
        # percentilni polozaj i-tog elementa (i od 1)
        def p_vi(i):
            return 100.0 * (i - 0.5) / n

        # rubni slucajevi
        if p <= p_vi(1):
            return sorted_data[0]
        if p >= p_vi(n):
            return sorted_data[n - 1]

        # pronadji i takav da p(v[i]) < p < p(v[i+1])
        for i in range(1, n):
            if p_vi(i) <= p <= p_vi(i + 1):
                val = sorted_data[i - 1] + n * (p - p_vi(i)) * (sorted_data[i] - sorted_data[i - 1]) / 100.0
                return val

        return sorted_data[n - 1]


# --- DistributionTester ---

class DistributionTester:
    def __init__(self, generator, percentile_strategy):
        self.generator = generator
        self.percentile_strategy = percentile_strategy
        self.data = []

    def set_generator(self, generator):
        self.generator = generator

    def set_percentile_strategy(self, strategy):
        self.percentile_strategy = strategy

    def generate_data(self, n):
        self.data = self.generator.generate(n)

    def percentile(self, p):
        sorted_data = sorted(self.data)
        return self.percentile_strategy.compute(sorted_data, p)

    def print_deciles(self):
        for d in range(10, 100, 10):
            val = self.percentile(d)
            print(f"  {d}. percentil = {val:.4f}")


# --- Testni program ---

if __name__ == "__main__":
    random.seed(42)

    
    print("=== Slijedno (korak 2), Nearest Rank ===")
    dt = DistributionTester(SequentialGenerator(start=0, step=2), NearestRankPercentile())
    dt.generate_data(20)
    print(f"Podaci: {dt.data}")
    dt.print_deciles()
    print()

    
    print("=== Normalna distribucija (mean=50, std=10), Interpolirani ===")
    dt.set_generator(NormalDistributionGenerator(mean=50, std=10))
    dt.set_percentile_strategy(InterpolatedPercentile())
    dt.generate_data(100)
    dt.print_deciles()
    print()

    
    print("=== Fibonacci, Nearest Rank ===")
    dt.set_generator(FibonacciGenerator())
    dt.set_percentile_strategy(NearestRankPercentile())
    dt.generate_data(15)
    print(f"Podaci: {dt.data}")
    dt.print_deciles()
