def min_path_sum(triangle):
    dp = [row[:] for row in triangle]  # Копируем треугольник
    # Проходим снизу вверх
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(len(triangle[i])):
            # К текущему элементу прибавляем минимум из двух возможных путей
            dp[i][j] += min(dp[i + 1][j], dp[i + 1][j + 1])  
    return dp[0][0]  # В вершине теперь минимальная сумма
def find_path(triangle):
    n = len(triangle)
    dp = [row[:] for row in triangle]  # Копируем для вычислений
    
    # Сначала вычисляем минимальные суммы снизу вверх
    for i in range(n - 2, -1, -1):
        for j in range(len(triangle[i])):
            dp[i][j] += min(dp[i + 1][j], dp[i + 1][j + 1])
    
    # Восстанавливаем путь сверху вниз
    path = [triangle[0][0]]  # Начинаем с вершины
    current_col = 0  # Текущая позиция в строке
    
    for i in range(1, n):
        # Выбираем путь с меньшей суммой
        if dp[i][current_col] < dp[i][current_col + 1]:
            path.append(triangle[i][current_col])
        else:
            path.append(triangle[i][current_col + 1])
            current_col += 1  # Перемещаемся вправо
    return path

# Примеры
triangle1 = [[2],[3,4],[6,5,7],[4,1,8,3]]
triangle2 = [[-1],[2,3],[1,-1,-3],[4,2,1,3]]

print("Пример 1:")
print("[2]")
print("[3,4]")
print("[6,5,7]")
print("[4,1,8,3]")
print(f"Минимальный путь: {find_path(triangle1)}")  
print(f"Сумма: {min_path_sum(triangle1)}")          

print("Пример 2:")
print("[-1]")
print("[2,3]")
print("[1,-1,-3]")
print("[4,2,1,3]")
print(f"Минимальный путь: {find_path(triangle2)}")  
print(f"Сумма: {min_path_sum(triangle2)}")         

input('Нажмите "Enter" для выхода')
