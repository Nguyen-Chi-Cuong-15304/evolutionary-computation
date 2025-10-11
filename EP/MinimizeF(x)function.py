# Tối thiểu hoá hàm số F(x) = sin(2πx) *e^(-x) trên đoạn [0, 2] sử dụng EP
import random
import math
import copy

# Đingh nghĩa hàm số F(x)
def F(x):
    return math.sin(2 * math.pi * x) * math.exp(-x)

# Tạo quần thể ban đầu với phân phối Gaussian
def initialize_population(pop_size, mean=1.0, stddev=0.1):
    population = []
    for _ in range(pop_size):
        x = max(0, min(2, random.gauss(mean, stddev)))  # Giới hạn x trong [0, 2]
        population.append(x)
    return population

# Hàm đánh giá fitness (giá trị hàm số F(x))
def evaluate_fitness(individual):
    return F(individual)

#Hàm đột biến với phân phối Gaussian
def mutate(x, sigma = 0.1):
    x_new = x + random.gauss(0, sigma) # x_new = x + N(0, sigma)
    return max(0, min(2, x_new))  # Giới hạn x trong [0, 2]

# Hàm chọn lọc (tournament selection)
def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    return min(selected, key=evaluate_fitness)

# Thuật toán EP
def evolutionary_programming(pop_size=50, num_generations=100, sigma=0.1):
    # Khởi tạo quần thể
    population = initialize_population(pop_size)
    
    for generation in range(num_generations):
        offspring = []
        for _ in range(pop_size):
            parent = tournament_selection(population)
            child = mutate(parent, sigma)
            offspring.append(child)
        
        # Kết hợp cha mẹ và con cái để chọn lọc các cá thể tốt nhất
        combined = population + offspring
        combined.sort(key=evaluate_fitness)
        # Giữ lại pop_size cá thể tốt nhất
        population = combined[:pop_size]
        
        # In kết quả mỗi 10 thế hệ
        if generation % 10 == 0 or generation == num_generations - 1:
            best_individual = min(population, key=evaluate_fitness)
            print(f"Generation {generation}: Best x = {best_individual:.4f}, F(x) = {evaluate_fitness(best_individual):.4f}")
    
    return min(population, key=evaluate_fitness)

def main():
    random.seed(42)  # Đảm bảo kết quả lặp lại
    best_x = evolutionary_programming(pop_size=50, num_generations=100, sigma=0.1)
    print(f"Best solution found: x = {best_x:.4f}, F(x) = {evaluate_fitness(best_x):.4f}")

if __name__ == "__main__":
    main()
