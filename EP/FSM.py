import random
import copy

# Lớp FSM
class FSM:
    def __init__(self, num_states):
        self.S = list(range(num_states))  # Tập hợp trạng thái: {0, 1, ..., num_states-1}
        self.I = [0, 1]  # Tập hợp đầu vào: {0, 1}
        self.O = [0, 1]  # Tập hợp đầu ra: {0, 1} (0: lẻ, 1: chẵn)
        # Hàm chuyển trạng thái δ: ma trận [state][input] -> next_state
        self.delta = [[random.randint(0, num_states-1) for _ in range(len(self.I))] for _ in range(num_states)]
        # Hàm đầu ra φ: đầu ra của mỗi trạng thái
        self.phi = [random.randint(0, 1) for _ in range(num_states)]
        self.current_state = 0  # Trạng thái bắt đầu

    def evaluate(self, input_string):
        self.current_state = 0  # Reset trạng thái ban đầu
        for symbol in input_string:
            input_idx = self.I.index(int(symbol))  # Chuyển symbol thành chỉ số trong I
            self.current_state = self.delta[self.current_state][input_idx]
        return self.phi[self.current_state]  # Trả về đầu ra dựa trên trạng thái cuối

# Hàm đánh giá fitness
def evaluate_fsm(fsm):
    test_cases = ["", "0", "1", "00", "01", "10", "11", "101", "110", "1000", "1111"]
    score = 0
    for test in test_cases:
        expected = test.count("1") % 2 == 0  # Chẵn -> True (1), Lẻ -> False (0)
        result = fsm.evaluate(test) == 1  # Chuyển đầu ra 1/0 thành True/False
        if result == expected:
            score += 1
    return score

# Hàm đột biến
def mutate_fsm(fsm):
    new_fsm = copy.deepcopy(fsm)
    if random.random() < 0.5:
        # Đột biến hàm chuyển trạng thái δ
        state = random.randint(0, len(new_fsm.S)-1)
        input_idx = random.randint(0, len(new_fsm.I)-1)
        new_fsm.delta[state][input_idx] = random.randint(0, len(new_fsm.S)-1)
    else:
        # Đột biến hàm đầu ra φ
        state = random.randint(0, len(new_fsm.S)-1)
        new_fsm.phi[state] = random.randint(0, 1)
    return new_fsm

# Hàm chọn lọc (tournament selection)
def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    return max(selected, key=evaluate_fsm)

# Thuật toán EP
def evolutionary_programming(pop_size=50, num_generations=100, num_states=4):
    # Khởi tạo quần thể
    population = [FSM(num_states) for _ in range(pop_size)]
    
    for generation in range(num_generations):
        # Tạo thế hệ con
        offspring = []
        for _ in range(pop_size):
            parent = tournament_selection(population)
            child = mutate_fsm(parent)
            offspring.append(child)
        
        # Gộp và chọn lọc
        combined = population + offspring
        population = sorted(combined, key=evaluate_fsm, reverse=True)[:pop_size]
        
        # In tiến trình
        best_fitness = evaluate_fsm(population[0])
        print(f"Generation {generation}: Best Fitness = {best_fitness}")

    # Trả về FSM tốt nhất
    return population[0]

# Chạy chương trình
def main():
    random.seed(42)  # Đảm bảo kết quả lặp lại
    best_fsm = evolutionary_programming(pop_size=50, num_generations=100, num_states=4)
    
    print("\nBest FSM:")
    print("States (S):", best_fsm.S)
    print("Inputs (I):", best_fsm.I)
    print("Outputs (O):", best_fsm.O)
    print("Transition Function (δ):", best_fsm.delta)
    print("Output Function (φ):", best_fsm.phi)
    print("Fitness:", evaluate_fsm(best_fsm))
    
    # Kiểm tra FSM
    test_cases = ["", "0", "1", "00", "01", "10", "11", "101", "110", "1000", "1111"]
    for test in test_cases:
        print(f"Input: {test}, Output: {best_fsm.evaluate(test)}, Expected: {test.count('1') % 2 == 0}")

if __name__ == "__main__":
    main()